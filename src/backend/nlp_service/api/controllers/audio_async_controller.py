"""
Async audio processing controller
New endpoints that use RabbitMQ messaging for async processing
"""

from fastapi import APIRouter, UploadFile, File, HTTPException, status, BackgroundTasks, Query
from typing import Optional
from uuid import UUID, uuid4
from datetime import datetime
import os
import tempfile
import logging

from api.messaging import (
    ProcessingTaskResponse,
    ProcessingStatusResponse,
    ProcessingStatusEnum
)
from producers import audio_processing_producer
from api.repositories.call_repository import CallRepository

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

router = APIRouter(
    prefix="/v1/audio-async",
    tags=["Processamento de Áudio Assíncrono"]
)

# Initialize services
call_repository = CallRepository()


@router.post("/submit", 
             status_code=status.HTTP_202_ACCEPTED,
             response_model=ProcessingTaskResponse)
async def submit_audio_for_processing(
    file: UploadFile = File(...),
    webhook_url: Optional[str] = Query(None, description="URL para receber notificações de status"),
    client_id: Optional[str] = Query(None, description="ID do cliente para isolamento"),
    priority: int = Query(5, ge=1, le=10, description="Prioridade do processamento (1=alta, 10=baixa)"),
    require_transcription: bool = Query(True, description="Incluir transcrição"),
    require_sentiment_analysis: bool = Query(True, description="Incluir análise de sentimento"),
    require_speaker_identification: bool = Query(True, description="Incluir identificação de speakers")
):
    """
    Submete arquivo de áudio para processamento assíncrono
    
    Retorna imediatamente um task_id para acompanhar o progresso.
    O processamento real acontece em background via RabbitMQ.
    """
    
    try:
        logger.info(f"📥 Recebido arquivo para processamento assíncrono: {file.filename}")
        
        # Validate file extension
        allowed_extensions = {".mp3", ".mpeg", ".ogg", ".wav", ".flac"}
        file_extension = f".{file.filename.split('.')[-1].lower()}"
        if file_extension not in allowed_extensions:
            raise HTTPException(
                status_code=status.HTTP_415_UNSUPPORTED_MEDIA_TYPE,
                detail=f"Formato não suportado. Use: {', '.join(allowed_extensions)}"
            )
        
        # Validate filename format (timestamp_cliente_atendente.ext)
        filename_without_ext = '.'.join(file.filename.split('.')[:-1])
        parts = filename_without_ext.split('_')
        if len(parts) != 3:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Nome do arquivo deve seguir o formato: timestamp_idcliente_idatendente.ext"
            )
        
        # Read file content
        file_content = await file.read()
        file_size = len(file_content)
        
        # Save file to temporary location for processing
        with tempfile.NamedTemporaryFile(delete=False, suffix=file_extension) as temp_file:
            temp_file.write(file_content)
            temp_file_path = temp_file.name
        
        # Estimate audio duration (simplified - could use librosa for accuracy)
        estimated_duration = file_size / (128 * 1024)  # Rough estimate based on file size
        
        # Create database record first
        call_analysis_id = uuid4()
        
        # Create initial database record
        await call_repository.create_call_analysis(
            id=call_analysis_id,
            filename=file.filename,
            processing_status=ProcessingStatusEnum.PENDING.value,
            upload_timestamp=datetime.utcnow()
        )
        
        # Submit to processing queue
        submission_result = audio_processing_producer.submit_audio_for_processing(
            call_analysis_id=call_analysis_id,
            audio_file_path=temp_file_path,
            audio_file_name=file.filename,
            audio_file_size=file_size,
            audio_duration=estimated_duration,
            audio_format=file_extension.replace('.', ''),
            priority=priority,
            client_id=client_id,
            webhook_url=webhook_url,
            require_transcription=require_transcription,
            require_sentiment_analysis=require_sentiment_analysis,
            require_speaker_identification=require_speaker_identification,
            estimated_completion_minutes=max(2, int(estimated_duration / 30))  # 2 min minimum
        )
        
        if not submission_result["success"]:
            # Cleanup temp file on failure
            os.unlink(temp_file_path)
            raise HTTPException(
                status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
                detail=f"Falha ao submeter para processamento: {submission_result.get('error', 'Erro desconhecido')}"
            )
        
        # Update database with task ID
        await call_repository.update_call_analysis(
            analysis_id=call_analysis_id,
            task_id=submission_result["task_id"],
            processing_status=ProcessingStatusEnum.PENDING.value
        )
        
        logger.info(f"✅ Arquivo submetido com sucesso: {submission_result['task_id']}")
        
        # Return task response
        return ProcessingTaskResponse(
            task_id=UUID(submission_result["task_id"]),
            status=ProcessingStatusEnum.PENDING,
            message="Arquivo submetido para processamento assíncrono",
            estimated_completion_time=datetime.fromisoformat(submission_result["estimated_completion_time"]) if submission_result.get("estimated_completion_time") else None,
            webhook_url=webhook_url
        )
        
    except HTTPException as http_exc:
        # Cleanup temp file on HTTP errors
        if 'temp_file_path' in locals():
            try:
                os.unlink(temp_file_path)
            except:
                pass
        raise http_exc
        
    except Exception as e:
        # Cleanup temp file on unexpected errors
        if 'temp_file_path' in locals():
            try:
                os.unlink(temp_file_path)
            except:
                pass
        
        logger.error(f"❌ Erro ao submeter arquivo {file.filename}: {e}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Erro interno ao submeter arquivo: {e}"
        )


@router.get("/status/{task_id}",
            response_model=ProcessingStatusResponse)
async def get_processing_status(task_id: UUID):
    """
    Consulta o status de uma tarefa de processamento
    
    Retorna informações sobre o progresso, resultados ou erros.
    """
    
    try:
        logger.info(f"📊 Consultando status da tarefa: {task_id}")
        
        # Get processing status from database
        call_analysis = await call_repository.get_call_analysis_by_task_id(str(task_id))
        
        if not call_analysis:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Tarefa não encontrada: {task_id}"
            )
        
        # Map database status to enum
        db_status = call_analysis.get("processing_status", "pending")
        try:
            status_enum = ProcessingStatusEnum(db_status)
        except ValueError:
            status_enum = ProcessingStatusEnum.PENDING
        
        # Calculate progress percentage
        progress_percentage = None
        current_step = None
        
        if status_enum == ProcessingStatusEnum.PENDING:
            progress_percentage = 0
            current_step = "Aguardando processamento"
        elif status_enum == ProcessingStatusEnum.IN_PROGRESS:
            progress_percentage = 50
            current_step = "Processando áudio"
        elif status_enum == ProcessingStatusEnum.COMPLETED:
            progress_percentage = 100
            current_step = "Concluído"
        elif status_enum == ProcessingStatusEnum.FAILED:
            progress_percentage = 0
            current_step = "Falhou"
        
        # Prepare results if completed
        results = None
        if status_enum == ProcessingStatusEnum.COMPLETED:
            results = {
                "call_id": call_analysis.get("call_id"),
                "transcript_id": call_analysis.get("transcript_id"),
                "analysis_score": call_analysis.get("overall_score"),
                "transcript_full": call_analysis.get("transcript_full"),
                "filename": call_analysis.get("filename")
            }
        
        return ProcessingStatusResponse(
            task_id=task_id,
            status=status_enum,
            progress_percentage=progress_percentage,
            current_step=current_step,
            created_at=call_analysis.get("created_at", datetime.utcnow()),
            started_at=call_analysis.get("started_at"),
            completed_at=call_analysis.get("completed_at"),
            results=results,
            error_message=call_analysis.get("error_message"),
            retry_count=call_analysis.get("retry_count", 0)
        )
        
    except HTTPException as http_exc:
        raise http_exc
        
    except Exception as e:
        logger.error(f"❌ Erro ao consultar status da tarefa {task_id}: {e}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Erro interno ao consultar status: {e}"
        )


@router.post("/batch-submit",
             status_code=status.HTTP_202_ACCEPTED)
async def submit_batch_audio_processing(
    files: list[UploadFile] = File(...),
    webhook_url: Optional[str] = Query(None, description="URL para notificações de todos os arquivos"),
    client_id: Optional[str] = Query(None, description="ID do cliente para o lote"),
    priority: int = Query(5, ge=1, le=10, description="Prioridade para todos os arquivos")
):
    """
    Submete múltiplos arquivos de áudio para processamento em lote
    
    Retorna uma lista de task_ids para acompanhar cada arquivo individualmente.
    """
    
    try:
        logger.info(f"📥 Recebido lote de {len(files)} arquivos para processamento")
        
        batch_tasks = []
        temp_files = []
        
        for file in files:
            # Validate file
            allowed_extensions = {".mp3", ".mpeg", ".ogg", ".wav", ".flac"}
            file_extension = f".{file.filename.split('.')[-1].lower()}"
            
            if file_extension not in allowed_extensions:
                continue  # Skip invalid files in batch
            
            # Read and save file
            file_content = await file.read()
            
            with tempfile.NamedTemporaryFile(delete=False, suffix=file_extension) as temp_file:
                temp_file.write(file_content)
                temp_files.append(temp_file.name)
                
                # Create database record
                call_analysis_id = uuid4()
                await call_repository.create_call_analysis(
                    id=call_analysis_id,
                    filename=file.filename,
                    processing_status=ProcessingStatusEnum.PENDING.value,
                    upload_timestamp=datetime.utcnow()
                )
                
                batch_tasks.append({
                    "call_analysis_id": str(call_analysis_id),
                    "audio_file_path": temp_file.name,
                    "audio_file_name": file.filename,
                    "audio_file_size": len(file_content),
                    "webhook_url": webhook_url
                })
        
        if not batch_tasks:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Nenhum arquivo válido encontrado no lote"
            )
        
        # Submit batch to producer
        batch_result = audio_processing_producer.submit_batch_audio_processing(
            audio_tasks=batch_tasks,
            batch_priority=priority,
            client_id=client_id
        )
        
        # Update database records with task IDs
        for i, result in enumerate(batch_result["results"]):
            if result["success"] and result["task_id"]:
                await call_repository.update_call_analysis(
                    analysis_id=UUID(batch_tasks[i]["call_analysis_id"]),
                    task_id=result["task_id"]
                )
        
        logger.info(f"✅ Lote submetido: {batch_result['successful_tasks']}/{batch_result['total_tasks']} sucessos")
        
        return {
            "batch_id": batch_result["batch_id"],
            "total_files": batch_result["total_tasks"],
            "successful_submissions": batch_result["successful_tasks"],
            "failed_submissions": batch_result["failed_tasks"],
            "success_rate": batch_result["success_rate"],
            "task_details": batch_result["results"],
            "message": f"Lote processado: {batch_result['successful_tasks']} sucessos, {batch_result['failed_tasks']} falhas"
        }
        
    except HTTPException as http_exc:
        # Cleanup temp files on error
        for temp_file in temp_files:
            try:
                os.unlink(temp_file)
            except:
                pass
        raise http_exc
        
    except Exception as e:
        # Cleanup temp files on error
        for temp_file in temp_files:
            try:
                os.unlink(temp_file)
            except:
                pass
        
        logger.error(f"❌ Erro ao processar lote: {e}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Erro interno ao processar lote: {e}"
        )


@router.delete("/cancel/{task_id}")
async def cancel_processing_task(task_id: UUID):
    """
    Cancela uma tarefa de processamento (se ainda não iniciada)
    """
    
    try:
        logger.info(f"🚫 Tentando cancelar tarefa: {task_id}")
        
        # Get current status
        call_analysis = await call_repository.get_call_analysis_by_task_id(str(task_id))
        
        if not call_analysis:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Tarefa não encontrada: {task_id}"
            )
        
        current_status = call_analysis.get("processing_status", "pending")
        
        # Can only cancel pending tasks
        if current_status != ProcessingStatusEnum.PENDING.value:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail=f"Não é possível cancelar tarefa com status: {current_status}"
            )
        
        # Update status to cancelled
        await call_repository.update_call_analysis(
            analysis_id=UUID(call_analysis["id"]),
            processing_status=ProcessingStatusEnum.CANCELLED.value,
            completed_at=datetime.utcnow()
        )
        
        logger.info(f"✅ Tarefa cancelada: {task_id}")
        
        return {
            "task_id": str(task_id),
            "status": "cancelled",
            "message": "Tarefa cancelada com sucesso",
            "cancelled_at": datetime.utcnow().isoformat()
        }
        
    except HTTPException as http_exc:
        raise http_exc
        
    except Exception as e:
        logger.error(f"❌ Erro ao cancelar tarefa {task_id}: {e}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Erro interno ao cancelar tarefa: {e}"
        )


@router.get("/queue-status")
async def get_queue_status():
    """
    Retorna informações sobre o status das filas de processamento
    """
    
    try:
        queue_status = audio_processing_producer.get_queue_status()
        producer_health = audio_processing_producer.health_check()
        
        return {
            "queue_info": queue_status,
            "producer_health": producer_health,
            "timestamp": datetime.utcnow().isoformat()
        }
        
    except Exception as e:
        logger.error(f"❌ Erro ao consultar status das filas: {e}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Erro interno ao consultar filas: {e}"
        )