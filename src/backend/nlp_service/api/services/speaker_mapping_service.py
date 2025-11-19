from typing import Dict, Any
import logging
from ..clients.openai_client import openai_client

logger = logging.getLogger(__name__)

async def map_speakers(watson_data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Recebe a resposta do Watson e determina qual speaker é o atendente.
    Utiliza (gpt-4o-mini) para identificar o atendente baseado nos primeiros segmentos da conversa.
    """
    logger.info("Iniciando mapeamento de speakers com GPT...")
    
    try:
        # Tentar identificar o atendente usando o GPT
        attendant_speaker = await openai_client.identify_speaker_role(watson_data)
        
        if attendant_speaker is not None:
            # Criar mapeamento baseado na identificação do GPT
            speaker_map = {}
            
            # Identificar todos os speakers presentes nos dados
            speakers = set()
            
            # Os speaker_labels estão no nível raiz da resposta do Watson
            speaker_labels = watson_data.get("speaker_labels", [])
            if speaker_labels:
                for segment in speaker_labels:
                    speakers.add(int(segment.get("speaker", 0)))
            
            # Se não encontrou speakers nos labels, tentar nos results
            if not speakers and "results" in watson_data:
                for result in watson_data["results"]:
                    if "speaker_labels" in result:
                        for segment in result["speaker_labels"]:
                            speakers.add(int(segment.get("speaker", 0)))
            
            # Se ainda não temos speakers, criar um mapeamento padrão
            if not speakers:
                speakers = {0, 1}  # Assume 2 speakers por padrão
            
            # Mapear todos os speakers encontrados
            for speaker in speakers:
                speaker_map[speaker] = (speaker == attendant_speaker)
            
            logger.info(f"Mapeamento de speakers definido via GPT: {speaker_map}")
            return {"speaker_map": speaker_map}
            
    except Exception as e:
        logger.error(f"Erro ao usar GPT para mapeamento de speakers: {str(e)}")
    
    # Fallback: usar lógica mockada se o GPT falhar
    logger.info("Usando fallback - assumindo speaker 0 como atendente")
    speaker_map = {0: True, 1: False}
    
    logger.info(f"Mapeamento de speakers definido (fallback): {speaker_map}")
    return {"speaker_map": speaker_map}
