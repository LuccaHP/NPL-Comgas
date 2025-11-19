from fastapi import UploadFile, HTTPException, status
from datetime import datetime
from typing import Dict, Any
import uuid
import logging

from api.clients import watson_stt_client
from api.repositories import call_repository
from api.models.schemas import FormattedTranscript, TranscriptSegment, ProcessingResult
from . import speaker_mapping_service, nlp_score_service
from .audio_analysis_service import AudioAnalysisService

logger = logging.getLogger(__name__)

class AudioProcessingService:
    
    def __init__(self):
        self.audio_analyzer = AudioAnalysisService()
    
    def _extract_metadata_from_filename(self, filename: str) -> Dict[str, Any]:
        """
        Extrai metadados do nome do arquivo seguindo o formato:
        {timestamp}_{id_cliente}_{id_atendente}.{extensao}
        """
        try:
            parts = filename.split('.')[0].split('_')
            if len(parts) != 3:
                raise ValueError("O nome do arquivo não segue o formato esperado.")
            
            timestamp_ms = int(parts[0])
            return {
                "date": datetime.fromtimestamp(timestamp_ms / 1000.0),
                "id_cliente": parts[1],
                "id_atendente": parts[2]
            }
        except (ValueError, IndexError) as e:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Nome de arquivo inválido: '{filename}'. Formato esperado: 'timestamp_idcliente_idatendente.extensao'. Erro: {e}"
            )

    def _extract_text_for_timeframe(self, watson_data: Dict[str, Any], start_time: float, end_time: float) -> str:
        """
        Extrai o texto correspondente a um intervalo de tempo específico.
        """
        text_parts = []

        for result in watson_data.get("results", []):
            for alternative in result.get("alternatives", []):
                timestamps = alternative.get("timestamps", [])
                if timestamps:
                    # Usar timestamps de palavras individuais
                    for word_info in timestamps:
                        word, word_start, word_end = word_info
                        # Incluir palavra se ela começa dentro do intervalo do speaker
                        if start_time <= word_start <= end_time:
                            text_parts.append(word)
                else:
                    # Fallback: se não houver timestamps, incluir todo o texto
                    # (isso não deveria acontecer com speaker_labels ativo)
                    text_parts.append(alternative.get("transcript", ""))

        return " ".join(text_parts).strip()

    def _format_watson_response(self, watson_data: Dict[str, Any], metadata: Dict[str, Any], speaker_map: Dict[int, bool], call_id: str, audio_data: bytes) -> FormattedTranscript:
        """
        Transforma a resposta do IBM Watson na estrutura de JSON desejada,
        usando o mapeamento de speaker para identificar o atendente.
        """
        segments = []
        full_transcript_text = ""

        # Construir texto completo primeiro
        for result in watson_data.get("results", []):
            for alternative in result.get("alternatives", []):
                full_transcript_text += alternative.get("transcript", "") + " "

        speaker_labels = watson_data.get("speaker_labels", [])

        if not speaker_labels:
            # Se não houver labels, cria um único segmento com todo o texto
            if full_transcript_text.strip():
                # Para segmento único, calcular delta_pitch do áudio inteiro
                delta_pitch = self.audio_analyzer.calculate_delta_pitch(audio_data, 0.0, float('inf'))
                segments.append(TranscriptSegment(
                    segment=full_transcript_text.strip(),
                    atendente=False,  # Default
                    start_time=0.0,
                    end_time=0.0,
                    delta_pitch=delta_pitch
                ))
        else:
            # Agrupar speaker_labels por speaker consecutivos
            logger.info(f"Processando {len(speaker_labels)} speaker labels")
            current_speaker = None
            current_start = None
            current_end = None
            
            # Lista para armazenar segmentos temporários (sem delta_pitch ainda)
            temp_segments = []
            
            # Processar cada speaker label
            for i, label in enumerate(speaker_labels):
                speaker = label['speaker']
                label_start = label['from']
                label_end = label['to']
                
                logger.debug(f"Label {i}: speaker={speaker}, from={label_start}, to={label_end}")
                
                if current_speaker is None:
                    # Primeiro segmento
                    current_speaker = speaker
                    current_start = label_start
                    current_end = label_end
                    logger.debug(f"Iniciando primeiro segmento: speaker={current_speaker}")
                elif speaker == current_speaker:
                    # Mesmo speaker, estender o segmento atual
                    current_end = label_end
                    logger.debug(f"Estendendo segmento: speaker={current_speaker}, end={current_end}")
                else:
                    # Speaker diferente, finalizar segmento anterior e iniciar novo
                    logger.info(f"Finalizando segmento: speaker={current_speaker}, from={current_start}, to={current_end}")
                    segment_text = self._extract_text_for_timeframe(watson_data, current_start, current_end)
                    logger.info(f"Texto extraído: '{segment_text}'")
                    
                    if segment_text.strip():
                        temp_segments.append({
                            "text": segment_text.strip(),
                            "atendente": speaker_map.get(current_speaker, False),
                            "start_time": current_start,
                            "end_time": current_end
                        })
                    
                    # Iniciar novo segmento
                    current_speaker = speaker
                    current_start = label_start
                    current_end = label_end
                    logger.debug(f"Iniciando novo segmento: speaker={current_speaker}")
            
            # Processar o último segmento
            if current_speaker is not None:
                logger.info(f"Finalizando último segmento: speaker={current_speaker}, from={current_start}, to={current_end}")
                segment_text = self._extract_text_for_timeframe(watson_data, current_start, current_end)
                logger.info(f"Texto extraído do último segmento: '{segment_text}'")
                
                if segment_text.strip():
                    temp_segments.append({
                        "text": segment_text.strip(),
                        "atendente": speaker_map.get(current_speaker, False),
                        "start_time": current_start,
                        "end_time": current_end
                    })
            
            # Calcular delta_pitch para todos os segmentos de uma vez
            if temp_segments:
                logger.info(f"Calculando delta_pitch para {len(temp_segments)} segmentos")
                segments_timings = [(seg["start_time"], seg["end_time"]) for seg in temp_segments]
                delta_pitches = self.audio_analyzer.calculate_delta_pitch_for_segments(audio_data, segments_timings)
                
                # Criar os segmentos finais com delta_pitch
                for i, temp_seg in enumerate(temp_segments):
                    segments.append(TranscriptSegment(
                        segment=temp_seg["text"],
                        atendente=temp_seg["atendente"],
                        start_time=temp_seg["start_time"],
                        end_time=temp_seg["end_time"],
                        delta_pitch=delta_pitches[i] if i < len(delta_pitches) else 0.0
                    ))

        logger.info(f"Total de segmentos criados: {len(segments)}")
        return FormattedTranscript(
            id=uuid.uuid4(),  # Generate a proper UUID
            id_cliente=metadata["id_cliente"],
            id_atendente=metadata["id_atendente"],
            date=metadata["date"],
            transcript=segments,
            full_text=full_transcript_text.strip()
        )

    async def process_audio(self, file: UploadFile) -> ProcessingResult:
        """
        Orquestra o pipeline completo de processamento de áudio.
        """
        metadata = self._extract_metadata_from_filename(file.filename)
        # Garantir que o filename esteja disponível para persistência
        metadata["filename"] = file.filename
        audio_content = await file.read()

        # Usar o timestamp do nome do arquivo como call_id
        call_id = f"{metadata['date'].strftime('%Y%m%d%H%M%S')}_{metadata['id_cliente']}_{metadata['id_atendente']}"

        # 1. Chamar o cliente de Speech-to-Text (IBM Watson)
        watson_response = await watson_stt_client.transcribe(audio_content)

        # 2. Chamar serviço interno para mapear quem é o atendente
        speaker_map_result = await speaker_mapping_service.map_speakers(watson_response)
        speaker_map = speaker_map_result['speaker_map']

        # 3. Formatar a resposta do Watson para o nosso modelo de dados
        formatted_data = self._format_watson_response(watson_response, metadata, speaker_map, call_id, audio_content)

        # 4. Chamar serviço interno de NLP para obter o score de qualidade
        score = await nlp_score_service.calculate_score(formatted_data)

        # 5. Persistir os dados nos bancos de dados (mockado)
        save_result = await call_repository.save_call_analysis(
            call_id=call_id,
            metadata=metadata,
            score=score,
            full_transcript=formatted_data.full_text
        )

        # 6. Retornar o resultado final consolidado
        return ProcessingResult(
            call_id=call_id,
            transcript_id=formatted_data.id,
            analysis_score=score,
            formatted_transcript=formatted_data
        )