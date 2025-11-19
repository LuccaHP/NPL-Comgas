"""
Webhook delivery producer
Handles publishing webhook delivery tasks to RabbitMQ
"""

import logging
from typing import Optional, Dict, Any
from uuid import uuid4, UUID
from datetime import datetime, timedelta

from api.messaging import (
    rabbitmq_client,
    WebhookDeliveryRequest,
    ProcessingCompleteMessage,
    ProcessingFailedMessage,
    RoutingKeysEnum,
    MessageTypeEnum
)

logger = logging.getLogger(__name__)


class WebhookProducer:
    """
    Producer for webhook delivery tasks
    Publishes webhook notifications for processing events
    """
    
    def __init__(self):
        self.client = rabbitmq_client
    
    def send_processing_complete_webhook(
        self,
        webhook_url: str,
        task_id: UUID,
        call_analysis_id: UUID,
        transcription: Optional[str] = None,
        sentiment_score: Optional[float] = None,
        sentiment_label: Optional[str] = None,
        speaker_mapping: Optional[Dict[str, Any]] = None,
        processing_duration: float = 0.0,
        processing_steps_completed: Optional[list[str]] = None,
        audio_duration: Optional[float] = None,
        transcription_confidence: Optional[float] = None,
        audio_quality_score: Optional[float] = None,
        additional_results: Optional[Dict[str, Any]] = None,
        webhook_headers: Optional[Dict[str, str]] = None,
        webhook_timeout: int = 30,
        max_delivery_attempts: int = 5,
        client_id: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Send webhook notification for successful processing completion
        
        Args:
            webhook_url: Target webhook URL
            task_id: Original processing task ID
            call_analysis_id: Database record ID
            transcription: Audio transcription text
            sentiment_score: Sentiment analysis score (-1 to 1)
            sentiment_label: Sentiment classification label
            speaker_mapping: Speaker identification results
            processing_duration: Total processing time in seconds
            processing_steps_completed: List of completed processing steps
            audio_duration: Audio duration in seconds
            transcription_confidence: Transcription confidence score
            audio_quality_score: Audio quality assessment
            additional_results: Additional processing results
            webhook_headers: Custom headers for webhook request
            webhook_timeout: Webhook timeout in seconds
            max_delivery_attempts: Maximum delivery attempts
            client_id: Client identifier
            
        Returns:
            Dict with delivery status and webhook information
        """
        
        try:
            # Create processing complete message for payload
            complete_message = ProcessingCompleteMessage(
                message_id=uuid4(),
                task_id=task_id,
                call_analysis_id=call_analysis_id,
                transcription=transcription,
                sentiment_score=sentiment_score,
                sentiment_label=sentiment_label,
                speaker_mapping=speaker_mapping,
                processing_duration=processing_duration,
                processing_steps_completed=processing_steps_completed or [],
                audio_duration=audio_duration,
                transcription_confidence=transcription_confidence,
                audio_quality_score=audio_quality_score,
                additional_results=additional_results or {}
            )
            
            # Create webhook delivery request
            webhook_request = WebhookDeliveryRequest(
                message_id=uuid4(),
                webhook_url=webhook_url,
                webhook_method="POST",
                webhook_headers=webhook_headers or {},
                webhook_timeout=webhook_timeout,
                payload=complete_message.model_dump(),
                payload_type="processing_complete",
                original_task_id=task_id,
                call_analysis_id=call_analysis_id,
                max_delivery_attempts=max_delivery_attempts,
                client_id=client_id
            )
            
            # Publish webhook delivery request
            success = self.client.publish_message(
                routing_key=RoutingKeysEnum.AUDIO_COMPLETED,
                message=webhook_request.model_dump(),
                priority=7  # High priority for webhooks
            )
            
            if success:
                logger.info(f"✅ Processing complete webhook queued: {task_id} -> {webhook_url}")
                return {
                    "success": True,
                    "webhook_id": str(webhook_request.message_id),
                    "task_id": str(task_id),
                    "webhook_url": webhook_url,
                    "payload_type": "processing_complete",
                    "status": "queued",
                    "max_attempts": max_delivery_attempts
                }
            else:
                logger.error(f"❌ Failed to queue processing complete webhook: {task_id}")
                return {
                    "success": False,
                    "task_id": str(task_id),
                    "webhook_url": webhook_url,
                    "error": "Failed to queue webhook delivery",
                    "status": "failed"
                }
                
        except Exception as e:
            logger.error(f"❌ Error sending processing complete webhook: {e}")
            return {
                "success": False,
                "task_id": str(task_id) if task_id else None,
                "webhook_url": webhook_url,
                "error": str(e),
                "status": "error"
            }
    
    def send_processing_failed_webhook(
        self,
        webhook_url: str,
        task_id: UUID,
        call_analysis_id: UUID,
        error_code: str,
        error_message: str,
        error_type: str = "processing_error",
        failed_step: Optional[str] = None,
        processing_duration: float = 0.0,
        steps_completed: Optional[list[str]] = None,
        is_retryable: bool = False,
        next_retry_at: Optional[datetime] = None,
        stack_trace: Optional[str] = None,
        system_info: Optional[Dict[str, Any]] = None,
        webhook_headers: Optional[Dict[str, str]] = None,
        webhook_timeout: int = 30,
        max_delivery_attempts: int = 3,
        client_id: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Send webhook notification for processing failure
        
        Args:
            webhook_url: Target webhook URL
            task_id: Failed processing task ID
            call_analysis_id: Database record ID
            error_code: Error code for categorization
            error_message: Detailed error message
            error_type: Type of error (validation, processing, timeout, etc.)
            failed_step: Processing step where failure occurred
            processing_duration: Processing time before failure
            steps_completed: Steps completed before failure
            is_retryable: Whether this error is retryable
            next_retry_at: Scheduled time for next retry
            stack_trace: Error stack trace for debugging
            system_info: System information at time of failure
            webhook_headers: Custom headers for webhook request
            webhook_timeout: Webhook timeout in seconds
            max_delivery_attempts: Maximum delivery attempts
            client_id: Client identifier
            
        Returns:
            Dict with delivery status and webhook information
        """
        
        try:
            # Create processing failed message for payload
            failed_message = ProcessingFailedMessage(
                message_id=uuid4(),
                task_id=task_id,
                call_analysis_id=call_analysis_id,
                error_code=error_code,
                error_message=error_message,
                error_type=error_type,
                failed_step=failed_step,
                processing_duration=processing_duration,
                steps_completed=steps_completed or [],
                is_retryable=is_retryable,
                next_retry_at=next_retry_at,
                stack_trace=stack_trace,
                system_info=system_info
            )
            
            # Create webhook delivery request
            webhook_request = WebhookDeliveryRequest(
                message_id=uuid4(),
                webhook_url=webhook_url,
                webhook_method="POST",
                webhook_headers=webhook_headers or {},
                webhook_timeout=webhook_timeout,
                payload=failed_message.model_dump(),
                payload_type="processing_failed",
                original_task_id=task_id,
                call_analysis_id=call_analysis_id,
                max_delivery_attempts=max_delivery_attempts,
                client_id=client_id
            )
            
            # Publish webhook delivery request
            success = self.client.publish_message(
                routing_key=RoutingKeysEnum.AUDIO_FAILED,
                message=webhook_request.model_dump(),
                priority=8  # Higher priority for failure notifications
            )
            
            if success:
                logger.info(f"✅ Processing failed webhook queued: {task_id} -> {webhook_url}")
                return {
                    "success": True,
                    "webhook_id": str(webhook_request.message_id),
                    "task_id": str(task_id),
                    "webhook_url": webhook_url,
                    "payload_type": "processing_failed",
                    "status": "queued",
                    "max_attempts": max_delivery_attempts,
                    "error_code": error_code
                }
            else:
                logger.error(f"❌ Failed to queue processing failed webhook: {task_id}")
                return {
                    "success": False,
                    "task_id": str(task_id),
                    "webhook_url": webhook_url,
                    "error": "Failed to queue webhook delivery",
                    "status": "failed"
                }
                
        except Exception as e:
            logger.error(f"❌ Error sending processing failed webhook: {e}")
            return {
                "success": False,
                "task_id": str(task_id) if task_id else None,
                "webhook_url": webhook_url,
                "error": str(e),
                "status": "error"
            }
    
    def send_custom_webhook(
        self,
        webhook_url: str,
        payload: Dict[str, Any],
        payload_type: str,
        task_id: Optional[UUID] = None,
        call_analysis_id: Optional[UUID] = None,
        webhook_method: str = "POST",
        webhook_headers: Optional[Dict[str, str]] = None,
        webhook_timeout: int = 30,
        max_delivery_attempts: int = 3,
        retry_backoff_seconds: int = 60,
        client_id: Optional[str] = None,
        priority: int = 5
    ) -> Dict[str, Any]:
        """
        Send custom webhook with arbitrary payload
        
        Args:
            webhook_url: Target webhook URL
            payload: Custom payload data
            payload_type: Type identifier for the payload
            task_id: Optional task ID for reference
            call_analysis_id: Optional call analysis ID
            webhook_method: HTTP method (POST, PUT, etc.)
            webhook_headers: Custom headers
            webhook_timeout: Timeout in seconds
            max_delivery_attempts: Maximum delivery attempts
            retry_backoff_seconds: Backoff time between retries
            client_id: Client identifier
            priority: Message priority (1-10)
            
        Returns:
            Dict with delivery status and webhook information
        """
        
        try:
            # Create webhook delivery request
            webhook_request = WebhookDeliveryRequest(
                message_id=uuid4(),
                webhook_url=webhook_url,
                webhook_method=webhook_method,
                webhook_headers=webhook_headers or {},
                webhook_timeout=webhook_timeout,
                payload=payload,
                payload_type=payload_type,
                original_task_id=task_id or uuid4(),
                call_analysis_id=call_analysis_id or uuid4(),
                max_delivery_attempts=max_delivery_attempts,
                retry_backoff_seconds=retry_backoff_seconds,
                client_id=client_id
            )
            
            # Publish webhook delivery request
            success = self.client.publish_message(
                routing_key=RoutingKeysEnum.AUDIO_COMPLETED,  # Use completed queue for custom webhooks
                message=webhook_request.model_dump(),
                priority=priority
            )
            
            if success:
                logger.info(f"✅ Custom webhook queued: {payload_type} -> {webhook_url}")
                return {
                    "success": True,
                    "webhook_id": str(webhook_request.message_id),
                    "webhook_url": webhook_url,
                    "payload_type": payload_type,
                    "status": "queued",
                    "max_attempts": max_delivery_attempts
                }
            else:
                logger.error(f"❌ Failed to queue custom webhook: {payload_type}")
                return {
                    "success": False,
                    "webhook_url": webhook_url,
                    "payload_type": payload_type,
                    "error": "Failed to queue webhook delivery",
                    "status": "failed"
                }
                
        except Exception as e:
            logger.error(f"❌ Error sending custom webhook: {e}")
            return {
                "success": False,
                "webhook_url": webhook_url,
                "payload_type": payload_type,
                "error": str(e),
                "status": "error"
            }
    
    def get_webhook_queue_status(self) -> Dict[str, Any]:
        """
        Get status of webhook delivery queues
        
        Returns:
            Dict with queue information for webhook-related queues
        """
        try:
            queues = ['audio.completed', 'audio.failed']
            queue_statuses = {}
            
            for queue_name in queues:
                queue_info = self.client.get_queue_info(queue_name)
                if queue_info:
                    queue_statuses[queue_name] = {
                        "message_count": queue_info["message_count"],
                        "consumer_count": queue_info["consumer_count"],
                        "status": "healthy" if queue_info["consumer_count"] > 0 else "no_consumers"
                    }
                else:
                    queue_statuses[queue_name] = {
                        "status": "unhealthy",
                        "error": "Failed to get queue information"
                    }
            
            return {
                "queues": queue_statuses,
                "timestamp": datetime.utcnow().isoformat()
            }
            
        except Exception as e:
            logger.error(f"❌ Error getting webhook queue status: {e}")
            return {
                "error": str(e),
                "timestamp": datetime.utcnow().isoformat()
            }
    
    def health_check(self) -> Dict[str, Any]:
        """
        Check health of webhook producer
        
        Returns:
            Dict with health status and connection info
        """
        try:
            # Check RabbitMQ connection
            rabbitmq_health = self.client.health_check()
            
            # Check webhook queues
            queue_status = self.get_webhook_queue_status()
            
            overall_status = "healthy"
            if rabbitmq_health["status"] != "healthy":
                overall_status = "unhealthy"
            elif "error" in queue_status:
                overall_status = "degraded"
            
            return {
                "service": "webhook_producer",
                "status": overall_status,
                "rabbitmq": rabbitmq_health,
                "queues": queue_status,
                "timestamp": datetime.utcnow().isoformat()
            }
            
        except Exception as e:
            logger.error(f"❌ Error in webhook producer health check: {e}")
            return {
                "service": "webhook_producer",
                "status": "error",
                "error": str(e),
                "timestamp": datetime.utcnow().isoformat()
            }


# Global instance
webhook_producer = WebhookProducer()


def get_webhook_producer() -> WebhookProducer:
    """Get the global webhook producer instance"""
    return webhook_producer