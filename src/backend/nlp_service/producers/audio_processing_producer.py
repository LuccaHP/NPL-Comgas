"""
Audio processing producer
Handles publishing audio processing tasks to RabbitMQ
"""

import logging
from typing import Optional, Dict, Any
from uuid import uuid4, UUID
from datetime import datetime, timedelta

from api.messaging import (
    rabbitmq_client,
    AudioProcessingMessage,
    RoutingKeysEnum,
    MessageTypeEnum
)

logger = logging.getLogger(__name__)


class AudioProcessingProducer:
    """
    Producer for audio processing tasks
    Publishes messages to audio.processing queue for async processing
    """
    
    def __init__(self):
        self.client = rabbitmq_client
    
    def submit_audio_for_processing(
        self,
        call_analysis_id: UUID,
        audio_file_path: str,
        audio_file_name: str,
        audio_file_size: Optional[int] = None,
        audio_duration: Optional[float] = None,
        audio_format: Optional[str] = None,
        processing_options: Optional[Dict[str, Any]] = None,
        priority: int = 5,
        client_id: Optional[str] = None,
        user_id: Optional[str] = None,
        webhook_url: Optional[str] = None,
        webhook_headers: Optional[Dict[str, str]] = None,
        require_transcription: bool = True,
        require_sentiment_analysis: bool = True,
        require_speaker_identification: bool = True,
        estimated_completion_minutes: int = 5
    ) -> Dict[str, Any]:
        """
        Submit audio file for async processing
        
        Args:
            call_analysis_id: Database record ID for the call analysis
            audio_file_path: Path to the audio file to process
            audio_file_name: Original name of the audio file
            audio_file_size: Size of audio file in bytes
            audio_duration: Duration of audio in seconds
            audio_format: Audio format (mp3, wav, etc.)
            processing_options: Additional processing configuration
            priority: Processing priority (1=highest, 10=lowest)
            client_id: Client identifier for isolation
            user_id: User who initiated the processing
            webhook_url: URL to notify when processing completes
            webhook_headers: Custom headers for webhook requests
            require_transcription: Whether transcription is required
            require_sentiment_analysis: Whether sentiment analysis is required
            require_speaker_identification: Whether speaker identification is required
            estimated_completion_minutes: Estimated time to complete processing
            
        Returns:
            Dict with task_id, status, message, and estimated_completion_time
        """
        
        try:
            # Generate unique task ID
            task_id = uuid4()
            message_id = uuid4()
            
            # Calculate estimated completion time
            estimated_completion_time = datetime.utcnow() + timedelta(minutes=estimated_completion_minutes)
            
            # Create processing message
            processing_message = AudioProcessingMessage(
                message_id=message_id,
                task_id=task_id,
                call_analysis_id=call_analysis_id,
                audio_file_path=audio_file_path,
                audio_file_name=audio_file_name,
                audio_file_size=audio_file_size,
                audio_duration=audio_duration,
                audio_format=audio_format,
                processing_options=processing_options or {},
                priority=priority,
                client_id=client_id,
                user_id=user_id,
                webhook_url=webhook_url,
                webhook_headers=webhook_headers,
                require_transcription=require_transcription,
                require_sentiment_analysis=require_sentiment_analysis,
                require_speaker_identification=require_speaker_identification
            )
            
            # Convert to dict for publishing
            message_data = processing_message.model_dump()
            
            # Publish to RabbitMQ
            success = self.client.publish_message(
                routing_key=RoutingKeysEnum.AUDIO_NEW,
                message=message_data,
                priority=priority
            )
            
            if success:
                logger.info(f"✅ Audio processing task submitted: {task_id}")
                return {
                    "success": True,
                    "task_id": str(task_id),
                    "status": "pending",
                    "message": "Audio processing task submitted successfully",
                    "estimated_completion_time": estimated_completion_time.isoformat(),
                    "webhook_url": webhook_url,
                    "priority": priority
                }
            else:
                logger.error(f"❌ Failed to submit audio processing task: {task_id}")
                return {
                    "success": False,
                    "task_id": str(task_id),
                    "status": "failed",
                    "message": "Failed to submit task to processing queue",
                    "error": "RabbitMQ publish failed"
                }
                
        except Exception as e:
            logger.error(f"❌ Error submitting audio processing task: {e}")
            return {
                "success": False,
                "task_id": None,
                "status": "failed",
                "message": "Internal error during task submission",
                "error": str(e)
            }
    
    def submit_batch_audio_processing(
        self,
        audio_tasks: list[Dict[str, Any]],
        batch_priority: int = 5,
        client_id: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Submit multiple audio files for processing in batch
        
        Args:
            audio_tasks: List of audio task dictionaries with required fields
            batch_priority: Priority for all tasks in batch
            client_id: Client identifier for the batch
            
        Returns:
            Dict with batch results and individual task statuses
        """
        
        batch_id = uuid4()
        results = []
        successful_tasks = 0
        failed_tasks = 0
        
        logger.info(f"🔄 Starting batch audio processing: {batch_id} ({len(audio_tasks)} tasks)")
        
        for i, task_data in enumerate(audio_tasks):
            try:
                # Ensure required fields are present
                required_fields = ['call_analysis_id', 'audio_file_path', 'audio_file_name']
                missing_fields = [field for field in required_fields if field not in task_data]
                
                if missing_fields:
                    result = {
                        "task_index": i,
                        "success": False,
                        "error": f"Missing required fields: {missing_fields}",
                        "task_id": None
                    }
                    results.append(result)
                    failed_tasks += 1
                    continue
                
                # Submit individual task
                task_result = self.submit_audio_for_processing(
                    call_analysis_id=UUID(task_data['call_analysis_id']),
                    audio_file_path=task_data['audio_file_path'],
                    audio_file_name=task_data['audio_file_name'],
                    audio_file_size=task_data.get('audio_file_size'),
                    audio_duration=task_data.get('audio_duration'),
                    audio_format=task_data.get('audio_format'),
                    processing_options=task_data.get('processing_options'),
                    priority=batch_priority,
                    client_id=client_id,
                    user_id=task_data.get('user_id'),
                    webhook_url=task_data.get('webhook_url'),
                    webhook_headers=task_data.get('webhook_headers'),
                    require_transcription=task_data.get('require_transcription', True),
                    require_sentiment_analysis=task_data.get('require_sentiment_analysis', True),
                    require_speaker_identification=task_data.get('require_speaker_identification', True)
                )
                
                result = {
                    "task_index": i,
                    "success": task_result["success"],
                    "task_id": task_result["task_id"],
                    "status": task_result["status"],
                    "estimated_completion_time": task_result.get("estimated_completion_time")
                }
                
                if task_result["success"]:
                    successful_tasks += 1
                else:
                    failed_tasks += 1
                    result["error"] = task_result.get("error", "Unknown error")
                
                results.append(result)
                
            except Exception as e:
                logger.error(f"❌ Error processing batch task {i}: {e}")
                result = {
                    "task_index": i,
                    "success": False,
                    "error": str(e),
                    "task_id": None
                }
                results.append(result)
                failed_tasks += 1
        
        logger.info(f"✅ Batch processing completed: {batch_id} ({successful_tasks} success, {failed_tasks} failed)")
        
        return {
            "batch_id": str(batch_id),
            "total_tasks": len(audio_tasks),
            "successful_tasks": successful_tasks,
            "failed_tasks": failed_tasks,
            "success_rate": successful_tasks / len(audio_tasks) if audio_tasks else 0,
            "results": results,
            "client_id": client_id,
            "batch_priority": batch_priority
        }
    
    def get_queue_status(self) -> Dict[str, Any]:
        """
        Get current status of audio processing queue
        
        Returns:
            Dict with queue information and health status
        """
        try:
            # Get queue information
            queue_info = self.client.get_queue_info('audio.processing')
            
            if queue_info:
                return {
                    "queue_name": "audio.processing",
                    "message_count": queue_info["message_count"],
                    "consumer_count": queue_info["consumer_count"],
                    "status": "healthy" if queue_info["consumer_count"] > 0 else "no_consumers",
                    "timestamp": datetime.utcnow().isoformat()
                }
            else:
                return {
                    "queue_name": "audio.processing",
                    "status": "unhealthy",
                    "error": "Failed to get queue information",
                    "timestamp": datetime.utcnow().isoformat()
                }
                
        except Exception as e:
            logger.error(f"❌ Error getting queue status: {e}")
            return {
                "queue_name": "audio.processing",
                "status": "error",
                "error": str(e),
                "timestamp": datetime.utcnow().isoformat()
            }
    
    def health_check(self) -> Dict[str, Any]:
        """
        Check health of audio processing producer
        
        Returns:
            Dict with health status and connection info
        """
        try:
            # Check RabbitMQ connection
            rabbitmq_health = self.client.health_check()
            
            # Check queue status
            queue_status = self.get_queue_status()
            
            overall_status = "healthy"
            if rabbitmq_health["status"] != "healthy":
                overall_status = "unhealthy"
            elif queue_status["status"] not in ["healthy", "no_consumers"]:
                overall_status = "degraded"
            
            return {
                "service": "audio_processing_producer",
                "status": overall_status,
                "rabbitmq": rabbitmq_health,
                "queue": queue_status,
                "timestamp": datetime.utcnow().isoformat()
            }
            
        except Exception as e:
            logger.error(f"❌ Error in health check: {e}")
            return {
                "service": "audio_processing_producer",
                "status": "error",
                "error": str(e),
                "timestamp": datetime.utcnow().isoformat()
            }


# Global instance
audio_processing_producer = AudioProcessingProducer()


def get_audio_processing_producer() -> AudioProcessingProducer:
    """Get the global audio processing producer instance"""
    return audio_processing_producer