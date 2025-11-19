import httpx
import os
from typing import Dict, Any
import logging

logger = logging.getLogger(__name__)

IBM_API_KEY = os.getenv("IBM_API_KEY")
IBM_URL = os.getenv("IBM_URL")

def _detect_audio_content_type(audio_data: bytes) -> str:
    """
    Detecta o tipo de conteúdo do áudio baseado nos magic bytes.
    """
    if audio_data.startswith(b'OggS'):
        return "audio/ogg; codecs=opus"
    elif audio_data.startswith(b'RIFF') and b'WAVE' in audio_data[:12]:
        return "audio/wav"
    elif audio_data.startswith(b'ID3') or audio_data.startswith(b'\xff\xfb'):
        return "audio/mp3"
    elif audio_data.startswith(b'fLaC'):
        return "audio/flac"
    else:
        # Default para OGG se não conseguir detectar
        return "audio/ogg; codecs=opus"

async def transcribe(audio_data: bytes) -> Dict[str, Any]:
    """
    Envia o áudio para o IBM Watson e retorna a transcrição em JSON.
    """
    if not IBM_API_KEY or not IBM_URL:
        logger.error("Credenciais do IBM Watson não configuradas")
        raise ValueError("IBM_API_KEY e IBM_URL devem estar configurados no arquivo .env")

    try:
        logger.info("Enviando áudio para IBM Watson STT...")

        # Detectar tipo de conteúdo automaticamente
        content_type = _detect_audio_content_type(audio_data)
        logger.info(f"Tipo de áudio detectado: {content_type}")

        # Preparar headers para autenticação (Watson usa Basic auth com apikey)
        headers = {
            "Content-Type": content_type
        }

        # Watson STT usa Basic auth com 'apikey' como username e a API key como password
        auth = ("apikey", IBM_API_KEY)

        async with httpx.AsyncClient(timeout=60.0) as client:
            response = await client.post(
                IBM_URL,
                headers=headers,
                content=audio_data,
                auth=auth
            )

            if response.status_code == 200:
                result = response.json()
                logger.info("Transcrição realizada com sucesso")
                return result
            else:
                logger.error(f"Erro na API do Watson: {response.status_code} - {response.text}")
                raise Exception(f"Erro na API do Watson: {response.status_code} - {response.text}")

    except httpx.TimeoutException:
        logger.error("Timeout na chamada para IBM Watson")
        raise Exception("Timeout na chamada para IBM Watson")
    except Exception as e:
        logger.error(f"Erro ao chamar IBM Watson: {str(e)}")
        raise Exception(f"Erro ao chamar IBM Watson: {str(e)}")
