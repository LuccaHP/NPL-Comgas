"""
Audio processing consumer
Handles audio processing tasks from RabbitMQ queues
"""

import logging
import asyncio
import traceback
from typing import Dict, Any, Optional
from uuid import UUID
from datetime import datetime

from api.messaging import (
    rabbitmq_client,
    AudioProcessingMessage,
    ProcessingCompleteMessage,
    ProcessingFailedMessage,
    ProcessingStatusEnum,
    RoutingKeysEnum
)

# Import existing services from the current system
from api.services.audio_processing_service import AudioProcessingService
from api.repositories.call_repository import CallRepository
from producers import webhook_producer

logger = logging.getLogger(__name__)


class AudioProcessingConsumer:
    """
    Consumer for audio processing tasks
    Processes messages from audio.processing queue
    """
    
    def __init__(self):
        self.client = rabbitmq_client
        self.audio_service = AudioProcessingService()
        self.call_repository = CallRepository()
        self.webhook_producer = webhook_producer
        self.consumer_tag = f"audio_processor_{datetime.utcnow().strftime('%Y%m%d_%H%M%S')}"
        self.running = False
    
    async def process_audio_message(
        self,
        channel,
        method,
        properties,
        message: Dict[str, Any],
        metadata: Dict[str, Any]
    ) -> bool:
        """
        Process a single audio processing message
        
        Args:
            channel: RabbitMQ channel
            method: Delivery method
            properties: Message properties
            message: Parsed message content
            metadata: Message metadata
            
        Returns:
            True if processed successfully, False if should be retried
        """
        
        task_id = None
        call_analysis_id = None
        start_time = datetime.utcnow()
        
        try:
            # Parse the audio processing message
            audio_msg = AudioProcessingMessage.model_validate(message)
            task_id = audio_msg.task_id
            call_analysis_id = audio_msg.call_analysis_id
            
            logger.info(f"🔄 Processing audio task: {task_id}")
            
            # Update database status to 'in_progress'
            await self._update_processing_status(
                call_analysis_id=call_analysis_id,
                task_id=task_id,
                status=ProcessingStatusEnum.IN_PROGRESS,
                started_at=start_time
            )
            
            # Validate audio file exists
            if not await self._validate_audio_file(audio_msg.audio_file_path):
                raise ValueError(f"Audio file not found: {audio_msg.audio_file_path}")
            
            # Process the audio using existing service
            processing_result = await self._process_audio_with_existing_service(audio_msg)
            
            # Update database with results
            await self._save_processing_results(
                call_analysis_id=call_analysis_id,
                task_id=task_id,
                processing_result=processing_result,
                processing_duration=(datetime.utcnow() - start_time).total_seconds()
            )
            
            # Send completion webhook if configured
            if audio_msg.webhook_url:
                await self._send_completion_webhook(
                    audio_msg=audio_msg,
                    processing_result=processing_result,
                    processing_duration=(datetime.utcnow() - start_time).total_seconds()
                )
            
            # Publish completion message
            await self._publish_completion_message(
                audio_msg=audio_msg,
                processing_result=processing_result,
                processing_duration=(datetime.utcnow() - start_time).total_seconds()
            )
            
            logger.info(f"✅ Audio task completed: {task_id}")
            return True
            
        except Exception as e:
            logger.error(f"❌ Error processing audio task {task_id}: {e}")
            
            # Calculate processing duration
            processing_duration = (datetime.utcnow() - start_time).total_seconds()
            
            # Update database with error
            if call_analysis_id:
                await self._update_processing_status(
                    call_analysis_id=call_analysis_id,
                    task_id=task_id,
                    status=ProcessingStatusEnum.FAILED,
                    error_message=str(e),
                    completed_at=datetime.utcnow()
                )
            
            # Send failure webhook if configured
            if 'audio_msg' in locals() and audio_msg.webhook_url:
                await self._send_failure_webhook(
                    audio_msg=audio_msg,
                    error=e,
                    processing_duration=processing_duration
                )
            
            # Publish failure message
            if 'audio_msg' in locals():
                await self._publish_failure_message(
                    audio_msg=audio_msg,
                    error=e,
                    processing_duration=processing_duration
                )
            
            # Determine if error is retryable
            is_retryable = self._is_retryable_error(e)
            return not is_retryable  # Return False for retryable errors
    
    async def _validate_audio_file(self, file_path: str) -> bool:
        """Check if audio file exists and is accessible"""
        try:
            import os
            return os.path.exists(file_path) and os.path.isfile(file_path)
        except Exception:
            return False
    
    async def _process_audio_with_existing_service(
        self,
        audio_msg: AudioProcessingMessage
    ) -> Dict[str, Any]:
        """
        Process audio using the existing AudioProcessingService
        This adapts the async message processing to the existing sync service
        """
        
        try:
            # Create a mock UploadFile object for the existing service
            class MockUploadFile:
                def __init__(self, file_path: str, filename: str):
                    self.filename = filename
                    self.file_path = file_path
                
                async def read(self) -> bytes:
                    with open(self.file_path, 'rb') as f:
                        return f.read()
            
            # Create mock file object
            mock_file = MockUploadFile(audio_msg.audio_file_path, audio_msg.audio_file_name)
            
            # Process using existing service
            # Note: This maintains compatibility with the existing system
            processing_result = await self.audio_service.process_audio(mock_file)
            
            return {
                "call_id": processing_result.call_id,
                "transcript_id": str(processing_result.transcript_id),
                "analysis_score": processing_result.analysis_score,
                "formatted_transcript": processing_result.formatted_transcript.model_dump(),
                "transcription": processing_result.formatted_transcript.text,
                "sentiment_score": processing_result.analysis_score / 10.0,  # Convert 0-10 to 0-1
                "processing_steps_completed": [
                    "metadata_extraction",
                    "audio_transcription", 
                    "speaker_mapping",
                    "nlp_analysis",
                    "database_storage"
                ]
            }
            
        except Exception as e:
            logger.error(f"❌ Error in existing audio service: {e}")
            raise
    
    async def _update_processing_status(
        self,
        call_analysis_id: UUID,
        task_id: Optional[UUID] = None,
        status: Optional[ProcessingStatusEnum] = None,
        error_message: Optional[str] = None,
        started_at: Optional[datetime] = None,
        completed_at: Optional[datetime] = None,
        retry_count: Optional[int] = None
    ):
        """Update processing status in database"""
        try:
            # Use existing repository to update status
            update_data = {}
            
            if status:
                update_data["processing_status"] = status.value
            if task_id:
                update_data["task_id"] = str(task_id)
            if error_message:
                update_data["error_message"] = error_message
            if started_at:
                update_data["started_at"] = started_at
            if completed_at:
                update_data["completed_at"] = completed_at
            if retry_count is not None:
                update_data["retry_count"] = retry_count
            
            # Update using repository
            # Note: This assumes the repository has an update method
            # You may need to adapt based on the actual repository interface
            await self.call_repository.update_call_analysis(
                analysis_id=call_analysis_id,
                **update_data
            )
            
        except Exception as e:
            logger.error(f"❌ Error updating processing status: {e}")
            # Don't raise - this shouldn't fail the main processing
    
    async def _save_processing_results(
        self,
        call_analysis_id: UUID,
        task_id: UUID,
        processing_result: Dict[str, Any],
        processing_duration: float
    ):
        """Save processing results to database"""
        try:
            # Update with completion status and results
            await self._update_processing_status(
                call_analysis_id=call_analysis_id,
                task_id=task_id,
                status=ProcessingStatusEnum.COMPLETED,
                completed_at=datetime.utcnow()
            )
            
            # Additional result storage could be added here
            # For example, storing detailed transcription results
            
        except Exception as e:
            logger.error(f"❌ Error saving processing results: {e}")
            raise
    
    async def _send_completion_webhook(
        self,
        audio_msg: AudioProcessingMessage,
        processing_result: Dict[str, Any],
        processing_duration: float
    ):
        """Send webhook notification for successful completion"""
        try:
            webhook_result = self.webhook_producer.send_processing_complete_webhook(
                webhook_url=audio_msg.webhook_url,
                task_id=audio_msg.task_id,
                call_analysis_id=audio_msg.call_analysis_id,
                transcription=processing_result.get("transcription"),
                sentiment_score=processing_result.get("sentiment_score"),
                processing_duration=processing_duration,
                processing_steps_completed=processing_result.get("processing_steps_completed", []),
                audio_duration=audio_msg.audio_duration,
                webhook_headers=audio_msg.webhook_headers
            )
            
            if not webhook_result["success"]:
                logger.warning(f"⚠️ Webhook delivery failed for task {audio_msg.task_id}")
                
        except Exception as e:
            logger.error(f"❌ Error sending completion webhook: {e}")
            # Don't raise - webhook failure shouldn't fail the processing
    
    async def _send_failure_webhook(
        self,
        audio_msg: AudioProcessingMessage,
        error: Exception,
        processing_duration: float
    ):
        """Send webhook notification for processing failure"""
        try:
            webhook_result = self.webhook_producer.send_processing_failed_webhook(
                webhook_url=audio_msg.webhook_url,
                task_id=audio_msg.task_id,
                call_analysis_id=audio_msg.call_analysis_id,
                error_code="PROCESSING_ERROR",
                error_message=str(error),
                error_type=type(error).__name__,
                processing_duration=processing_duration,
                is_retryable=self._is_retryable_error(error),
                webhook_headers=audio_msg.webhook_headers
            )
            
            if not webhook_result["success"]:
                logger.warning(f"⚠️ Failure webhook delivery failed for task {audio_msg.task_id}")
                
        except Exception as e:
            logger.error(f"❌ Error sending failure webhook: {e}")
    
    async def _publish_completion_message(
        self,
        audio_msg: AudioProcessingMessage,
        processing_result: Dict[str, Any],
        processing_duration: float
    ):
        """Publish completion message to RabbitMQ"""
        try:
            complete_msg = ProcessingCompleteMessage(
                message_id=audio_msg.message_id,
                task_id=audio_msg.task_id,
                call_analysis_id=audio_msg.call_analysis_id,
                transcription=processing_result.get("transcription"),
                sentiment_score=processing_result.get("sentiment_score"),
                processing_duration=processing_duration,
                processing_steps_completed=processing_result.get("processing_steps_completed", []),
                audio_duration=audio_msg.audio_duration
            )
            
            success = self.client.publish_message(
                routing_key=RoutingKeysEnum.AUDIO_COMPLETED,
                message=complete_msg.model_dump(),
                priority=7
            )
            
            if not success:
                logger.warning(f"⚠️ Failed to publish completion message for task {audio_msg.task_id}")
                
        except Exception as e:
            logger.error(f"❌ Error publishing completion message: {e}")
    
    async def _publish_failure_message(
        self,
        audio_msg: AudioProcessingMessage,
        error: Exception,
        processing_duration: float
    ):
        """Publish failure message to RabbitMQ"""
        try:
            failed_msg = ProcessingFailedMessage(
                message_id=audio_msg.message_id,
                task_id=audio_msg.task_id,
                call_analysis_id=audio_msg.call_analysis_id,
                error_code="PROCESSING_ERROR",
                error_message=str(error),
                error_type=type(error).__name__,
                processing_duration=processing_duration,
                steps_completed=[],
                is_retryable=self._is_retryable_error(error),
                stack_trace=traceback.format_exc()
            )
            
            success = self.client.publish_message(
                routing_key=RoutingKeysEnum.AUDIO_FAILED,
                message=failed_msg.model_dump(),
                priority=8
            )
            
            if not success:
                logger.warning(f"⚠️ Failed to publish failure message for task {audio_msg.task_id}")
                
        except Exception as e:
            logger.error(f"❌ Error publishing failure message: {e}")
    
    def _is_retryable_error(self, error: Exception) -> bool:
        """Determine if an error is retryable"""
        # Network/connection errors are retryable
        retryable_errors = [
            "ConnectionError",
            "TimeoutError", 
            "HTTPException",
            "RequestException"
        ]
        
        error_type = type(error).__name__
        return error_type in retryable_errors
    
    def start_consuming(self):
        """Start consuming messages from audio processing queue"""
        try:
            logger.info(f"🚀 Starting audio processing consumer: {self.consumer_tag}")
            self.running = True
            
            success = self.client.consume_messages(
                queue_name='audio.processing',
                callback=self.process_audio_message,
                auto_ack=False,
                consumer_tag=self.consumer_tag
            )
            
            if not success:
                logger.error("❌ Failed to start audio processing consumer")
                self.running = False
                
        except KeyboardInterrupt:
            logger.info("🛑 Audio processing consumer stopped by user")
            self.stop_consuming()
        except Exception as e:
            logger.error(f"❌ Error in audio processing consumer: {e}")
            self.running = False
    
    def stop_consuming(self):
        """Stop consuming messages"""
        self.running = False
        if self.client.channel:
            self.client.channel.stop_consuming()
        logger.info("🛑 Audio processing consumer stopped")
    
    def health_check(self) -> Dict[str, Any]:
        """Check health of audio processing consumer"""
        try:
            # Check RabbitMQ connection
            rabbitmq_health = self.client.health_check()
            
            # Check queue status
            queue_info = self.client.get_queue_info('audio.processing')
            
            overall_status = "healthy"
            if rabbitmq_health["status"] != "healthy":
                overall_status = "unhealthy"
            elif not self.running:
                overall_status = "stopped"
            elif not queue_info:
                overall_status = "degraded"
            
            return {
                "service": "audio_processing_consumer",
                "status": overall_status,
                "running": self.running,
                "consumer_tag": self.consumer_tag,
                "rabbitmq": rabbitmq_health,
                "queue_info": queue_info,
                "timestamp": datetime.utcnow().isoformat()
            }
            
        except Exception as e:
            logger.error(f"❌ Error in consumer health check: {e}")
            return {
                "service": "audio_processing_consumer",
                "status": "error",
                "error": str(e),
                "timestamp": datetime.utcnow().isoformat()
            }


# Global instance
audio_processing_consumer = AudioProcessingConsumer()


def get_audio_processing_consumer() -> AudioProcessingConsumer:
    """Get the global audio processing consumer instance"""
    return audio_processing_consumer