from fastapi import APIRouter, UploadFile, File, HTTPException, status
from api.services.audio_processing_service import AudioProcessingService
from api.models.schemas import ProcessingResult
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

router = APIRouter(
    prefix="/v1/audio",
    tags=["Processamento de Áudio"]
)

audio_service = AudioProcessingService()

@router.post("/process", 
             status_code=status.HTTP_201_CREATED,
             response_model=ProcessingResult)
async def process_audio_file(file: UploadFile = File(...)):
    """
    Recebe um arquivo de áudio, orquestra todo o processo de análise
    e retorna o resultado consolidado.
    """
    try:
        logger.info(f"Recebido arquivo: {file.filename}")
        
        allowed_extensions = {".mp3", ".mpeg", ".ogg", ".wav", ".flac"}
        file_extension = f".{file.filename.split('.')[-1].lower()}"
        if file_extension not in allowed_extensions:
            raise HTTPException(
                status_code=status.HTTP_415_UNSUPPORTED_MEDIA_TYPE,
                detail=f"Formato de arquivo não suportado. Use um dos seguintes: {', '.join(allowed_extensions)}"
            )

        result = await audio_service.process_audio(file)
        
        logger.info(f"Arquivo {file.filename} processado com sucesso.")
        return result

    except HTTPException as http_exc:
        raise http_exc
    except Exception as e:
        logger.error(f"Erro ao processar o arquivo {file.filename}: {e}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Ocorreu um erro interno ao processar o áudio: {e}"
        )