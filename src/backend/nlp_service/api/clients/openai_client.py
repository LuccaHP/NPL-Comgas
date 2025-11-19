import os
import logging
from typing import Dict, Any, Optional
from openai import AsyncOpenAI

logger = logging.getLogger(__name__)

class OpenAIClient:
    def __init__(self):
        self.api_key = os.getenv("OPENAI_API_KEY")
        self.client = None
        self.model = "gpt-4o-mini"
        if self.api_key:
            self.client = AsyncOpenAI(api_key=self.api_key)
        else:
            logger.warning("OPENAI_API_KEY não encontrada nas variáveis de ambiente")
    
    def is_configured(self) -> bool:
        """Verifica se o cliente está configurado corretamente"""
        return self.client is not None
    
    async def identify_speaker_role(self, transcript_segments: Dict[str, Any]) -> Optional[int]:
        """
        Identifica qual speaker é o atendente da Comgás baseado nos primeiros segmentos da transcrição.
        
        Args:
            transcript_segments: Dados dos segmentos de transcrição do Watson
            
        Returns:
            Optional[int]: O número do speaker que é o atendente (0 ou 1), ou None se não conseguir identificar
        """
        try:
            # Verificar se o cliente está configurado
            if not self.is_configured():
                logger.error("Cliente OpenAI não configurado - OPENAI_API_KEY não encontrada")
                return None
            
            # Extrair os primeiros segmentos de cada speaker para análise
            speaker_samples = self._extract_speaker_samples(transcript_segments)
            
            if not speaker_samples:
                logger.warning("Nenhum segmento de speaker encontrado para análise")
                return None
            
            # Criar prompt para identificação do atendente
            prompt = self._create_identification_prompt(speaker_samples)
            
            # Fazer a chamada para o GPT
            response = await self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {
                        "role": "system",
                        "content": "Você é um especialista em análise de conversas de atendimento ao cliente. Sua tarefa é identificar qual speaker é o atendente da Comgás baseado nos primeiros trechos da conversa."
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                temperature=0.1,
                max_tokens=50
            )
            
            # Extrair e validar a resposta
            answer = response.choices[0].message.content.strip()
            speaker_number = self._parse_speaker_response(answer)
            
            logger.info(f"GPT identificou o speaker {speaker_number} como atendente")
            return speaker_number
            
        except Exception as e:
            logger.error(f"Erro ao identificar speaker com GPT: {str(e)}")
            return None
    
    def _extract_speaker_samples(self, transcript_segments: Dict[str, Any]) -> Dict[int, str]:
        """Extrai amostras de texto dos primeiros segmentos de cada speaker"""
        speaker_samples = {}
        
        try:
            # Primeiro, tentar extrair de speaker_labels (estrutura do Watson STT)
            speaker_labels = transcript_segments.get("speaker_labels", [])
            
            if speaker_labels:
                logger.info(f"Encontrados {len(speaker_labels)} speaker labels do Watson")
                
                # Agrupar texto por speaker dos primeiros segmentos
                for i, label in enumerate(speaker_labels[:30]):  # Analisar os primeiros 30 segmentos
                    speaker = int(label.get('speaker', 0))
                    
                    if speaker not in speaker_samples:
                        speaker_samples[speaker] = ""
                    
                    # No Watson, precisamos pegar o texto dos results correspondentes
                    # Vamos tentar encontrar o texto correspondente a este segmento
                    
                    # Para simplicidade, vamos usar o tempo para encontrar o texto correspondente
                    start_time = label.get('from', 0)
                    end_time = label.get('to', 0)
                    
                    # Buscar o texto correspondente nos results
                    if "results" in transcript_segments:
                        for result in transcript_segments["results"]:
                            if "alternatives" in result and result["alternatives"]:
                                alternative = result["alternatives"][0]
                                
                                # Se há timestamps, verificar se coincide com o speaker label
                                if "timestamps" in alternative:
                                    for word_info in alternative["timestamps"]:
                                        word = word_info[0]
                                        word_start = word_info[1]
                                        word_end = word_info[2]
                                        
                                        # Se o timestamp da palavra está dentro do range do speaker
                                        if start_time <= word_start <= end_time:
                                            speaker_samples[speaker] += f" {word}"
                                else:
                                    # Se não há timestamps, usar todo o texto (menos preciso)
                                    transcript_text = alternative.get("transcript", "")
                                    # Dividir o texto proporcionalmente (aproximação)
                                    if i < 5:  # Apenas para os primeiros segmentos
                                        speaker_samples[speaker] += f" {transcript_text[:50]}"
                    
                    # Limitar o tamanho da amostra para cada speaker
                    if len(speaker_samples[speaker]) > 200:
                        speaker_samples[speaker] = speaker_samples[speaker][:200]
                        break
            
            # Estrutura alternativa: verificar se há results com speaker_labels dentro
            elif "results" in transcript_segments:
                results = transcript_segments["results"]
                
                for result in results[:15]:  # Analisar os primeiros 15 resultados
                    # Verificar se há speaker_labels no resultado
                    if "speaker_labels" in result:
                        for segment in result["speaker_labels"]:
                            speaker = int(segment.get("speaker", 0))
                            transcript_text = segment.get("transcript", "")
                            
                            if speaker not in speaker_samples:
                                speaker_samples[speaker] = ""
                            
                            speaker_samples[speaker] += f" {transcript_text}"
                            
                            # Limitar o tamanho da amostra para cada speaker
                            if len(speaker_samples[speaker]) > 300:
                                speaker_samples[speaker] = speaker_samples[speaker][:300]
                    
                    # Alternativa: verificar se há alternatives com speaker info
                    elif "alternatives" in result and result["alternatives"]:
                        alt = result["alternatives"][0]
                        if "words" in alt:
                            for word_info in alt["words"][:20]:  # Primeiras 20 palavras
                                if "speaker" in word_info:
                                    speaker = int(word_info["speaker"])
                                    word = word_info.get("word", "")
                                    
                                    if speaker not in speaker_samples:
                                        speaker_samples[speaker] = ""
                                    
                                    speaker_samples[speaker] += f" {word}"
            
            # Limpar espaços extras e garantir que temos pelo menos dados para análise
            for speaker in speaker_samples:
                speaker_samples[speaker] = speaker_samples[speaker].strip()
            
            # Se temos menos de 2 speakers, tentar criar baseado no texto completo
            if len(speaker_samples) < 2 and "results" in transcript_segments:
                # Estratégia: pegar o texto completo e dividir em duas partes
                full_text = ""
                for result in transcript_segments["results"]:
                    if "alternatives" in result and result["alternatives"]:
                        full_text += result["alternatives"][0].get("transcript", "") + " "
                
                if full_text.strip():
                    # Dividir o texto em duas partes aproximadamente iguais
                    words = full_text.split()
                    if len(words) > 4:
                        mid_point = len(words) // 2
                        speaker_samples[0] = " ".join(words[:mid_point])
                        speaker_samples[1] = " ".join(words[mid_point:])
                
        except Exception as e:
            logger.error(f"Erro ao extrair amostras de speakers: {str(e)}")
            # Fallback: tentar extrair texto básico para análise
            try:
                if "results" in transcript_segments:
                    full_text = ""
                    for result in transcript_segments["results"][:3]:  # Apenas primeiros 3 results
                        if "alternatives" in result and result["alternatives"]:
                            full_text += result["alternatives"][0].get("transcript", "") + " "
                    
                    if full_text.strip():
                        # Criar duas amostras básicas
                        speaker_samples = {
                            0: full_text[:100],
                            1: "[Dados limitados para análise]"
                        }
            except:
                speaker_samples = {0: "[Dados não disponíveis]", 1: "[Dados não disponíveis]"}
        
        logger.info(f"Amostras extraídas para {len(speaker_samples)} speakers")
        for speaker_id, sample in speaker_samples.items():
            logger.debug(f"Speaker {speaker_id}: {sample[:50]}...")
            
        return speaker_samples
    
    def _create_identification_prompt(self, speaker_samples: Dict[int, str]) -> str:
        """Cria o prompt para identificação do atendente"""
        prompt = """Analise os trechos de conversa abaixo e identifique qual speaker é o atendente da Comgás.

O atendente normalmente:
- Cumprimenta primeiro (ex: "Oi", "Bom dia", "Comgás, em que posso ajudar")
- Faz perguntas para entender o problema
- Oferece soluções ou direcionamentos
- Usa linguagem mais formal e profissional

"""
        
        for speaker_id, text in speaker_samples.items():
            prompt += f"\nSpeaker {speaker_id}: \"{text}\"\n"
        
        prompt += "\nResponda apenas com o número do speaker que é o atendente (0 ou 1):"
        
        return prompt
    
    def _parse_speaker_response(self, response: str) -> Optional[int]:
        """Extrai o número do speaker da resposta do GPT"""
        try:
            # Procurar por dígitos na resposta
            import re
            numbers = re.findall(r'\b[01]\b', response)
            if numbers:
                return int(numbers[0])
            
            # Tentar encontrar palavras-chave
            if "speaker 0" in response.lower() or " 0" in response:
                return 0
            elif "speaker 1" in response.lower() or " 1" in response:
                return 1
                
        except Exception as e:
            logger.error(f"Erro ao parsear resposta do GPT: {str(e)}")
        
        return None


# Instância singleton para reutilização
openai_client = OpenAIClient()
