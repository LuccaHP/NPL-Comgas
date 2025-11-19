"""
Webhook Delivery Service
Handles webhook creation, delivery, and retry logic
"""

import asyncio
import logging
import uuid
from datetime import datetime, timedelta
from typing import Dict, Any, Optional, List
import httpx
import json

from api.models.webhook_delivery import (
    WebhookDelivery, 
    WebhookAttempt, 
    WebhookStatusEnum, 
    WebhookEventTypeEnum
)
from api.repositories.webhook_repository import webhook_delivery_repository
from producers.webhook_producer import WebhookProducer

logger = logging.getLogger(__name__)


class WebhookDeliveryService:
    """Service for managing webhook deliveries"""
    
    def __init__(self):
        self.http_client = None
        self.webhook_producer = WebhookProducer()
        self.repository = webhook_delivery_repository
    
    async def __aenter__(self):
        """Async context manager entry"""
        self.http_client = httpx.AsyncClient(
            timeout=httpx.Timeout(30.0),  # 30 second timeout
            limits=httpx.Limits(max_keepalive_connections=5, max_connections=10)
        )
        return self
    
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        """Async context manager exit"""
        if self.http_client:
            await self.http_client.aclose()
    
    def create_webhook(
        self,
        webhook_id: str,
        event_type: WebhookEventTypeEnum,
        target_url: str,
        payload: Dict[str, Any],
        source_task_id: Optional[str] = None,
        call_analysis_id: Optional[uuid.UUID] = None,
        headers: Optional[Dict[str, str]] = None,
        max_attempts: int = 3,
        retry_delay_seconds: int = 5,
        expires_in_hours: Optional[int] = 24,
        http_method: str = 'POST'
    ) -> WebhookDelivery:
        """
        Create a new webhook for delivery
        
        Args:
            webhook_id: Unique webhook identifier
            event_type: Type of event triggering the webhook
            target_url: URL to deliver webhook to
            payload: Webhook payload data
            source_task_id: ID of the processing task that triggered this webhook
            call_analysis_id: ID of the call analysis record
            headers: Custom HTTP headers
            max_attempts: Maximum delivery attempts
            retry_delay_seconds: Initial retry delay
            expires_in_hours: Hours until webhook expires (None for no expiration)
            http_method: HTTP method to use
            
        Returns:
            Created WebhookDelivery instance
        """
        webhook_delivery = WebhookDelivery.create_webhook(
            webhook_id=webhook_id,
            event_type=event_type,
            target_url=target_url,
            payload=payload,
            source_task_id=source_task_id,
            call_analysis_id=call_analysis_id,
            headers=headers,
            max_attempts=max_attempts,
            retry_delay_seconds=retry_delay_seconds,
            expires_in_hours=expires_in_hours,
            created_by="webhook_service",
            http_method=http_method
        )
        
        # Save to database
        webhook_delivery = self.repository.create_webhook_delivery(webhook_delivery)
        
        logger.info(f"Created webhook {webhook_id} for delivery to {target_url}")
        
        return webhook_delivery
    
    async def schedule_webhook_delivery(self, webhook_delivery: WebhookDelivery) -> bool:
        """
        Schedule webhook for immediate delivery via message queue
        
        Args:
            webhook_delivery: WebhookDelivery instance to schedule
            
        Returns:
            True if successfully scheduled, False otherwise
        """
        try:
            # Create webhook delivery message
            from api.messaging.schemas import WebhookDeliveryRequest
            
            message = WebhookDeliveryRequest(
                webhook_id=webhook_delivery.webhook_id,
                delivery_id=str(webhook_delivery.id),
                target_url=webhook_delivery.target_url,
                payload=webhook_delivery.payload,
                headers=webhook_delivery.headers or {},
                http_method=webhook_delivery.http_method,
                max_attempts=webhook_delivery.max_attempts,
                retry_delay_seconds=webhook_delivery.retry_delay_seconds,
                attempt_count=webhook_delivery.attempt_count
            )
            
            # Publish to webhook queue
            await self.webhook_producer.publish_webhook_task(message)
            
            logger.info(f"Scheduled webhook {webhook_delivery.webhook_id} for delivery")
            return True
            
        except Exception as e:
            logger.error(f"Failed to schedule webhook {webhook_delivery.webhook_id}: {e}")
            return False
    
    async def deliver_webhook(self, delivery_id: uuid.UUID) -> bool:
        """
        Deliver a webhook and record the attempt
        
        Args:
            delivery_id: UUID of the webhook delivery
            
        Returns:
            True if delivery was successful, False otherwise
        """
        webhook_delivery = self.repository.get_webhook_delivery_by_id(delivery_id)
        if not webhook_delivery:
            logger.error(f"Webhook delivery {delivery_id} not found")
            return False
        
        # Check if webhook is ready for delivery
        if not webhook_delivery.is_ready_for_retry():
            logger.warning(f"Webhook {webhook_delivery.webhook_id} is not ready for delivery")
            return False
        
        # Mark as sending
        self.repository.mark_webhook_as_sending(delivery_id)
        
        # Record attempt start time
        attempt_start = datetime.utcnow()
        
        try:
            # Prepare request
            headers = webhook_delivery.headers or {}
            headers.setdefault('Content-Type', 'application/json')
            headers.setdefault('User-Agent', 'AsyncMessaging-Webhook/1.0')
            
            # Add webhook metadata headers
            headers['X-Webhook-Id'] = webhook_delivery.webhook_id
            headers['X-Event-Type'] = webhook_delivery.event_type.value
            headers['X-Attempt-Number'] = str(webhook_delivery.attempt_count + 1)
            headers['X-Max-Attempts'] = str(webhook_delivery.max_attempts)
            
            if webhook_delivery.source_task_id:
                headers['X-Source-Task-Id'] = webhook_delivery.source_task_id
            
            # Prepare body
            if webhook_delivery.http_method.upper() == 'GET':
                body = None
            else:
                body = json.dumps(webhook_delivery.payload)
            
            # Create attempt record
            attempt = WebhookAttempt(
                webhook_delivery_id=webhook_delivery.id,
                attempt_number=webhook_delivery.attempt_count + 1,
                attempted_at=attempt_start,
                request_url=webhook_delivery.target_url,
                request_method=webhook_delivery.http_method,
                request_headers=headers,
                request_body=body
            )
            
            # Make HTTP request
            response = await self.http_client.request(
                method=webhook_delivery.http_method,
                url=webhook_delivery.target_url,
                headers=headers,
                content=body
            )
            
            # Calculate response time
            response_time_ms = int((datetime.utcnow() - attempt_start).total_seconds() * 1000)
            
            # Update attempt record
            attempt.response_status = response.status_code
            attempt.response_headers = dict(response.headers)
            attempt.response_body = response.text[:4096]  # Limit response body size
            attempt.response_time_ms = response_time_ms
            attempt.duration_ms = response_time_ms
            
            # Record attempt in webhook delivery
            self.repository.record_webhook_attempt(
                delivery_id=delivery_id,
                response_status=response.status_code,
                response_body=response.text[:1024],  # Store limited response
                response_headers=dict(response.headers),
                error_message=None
            )
            
            # Save attempt record
            self.repository.create_webhook_attempt(attempt)
            
            success = 200 <= response.status_code < 300
            
            if success:
                logger.info(f"Successfully delivered webhook {webhook_delivery.webhook_id} "
                          f"(status: {response.status_code}, time: {response_time_ms}ms)")
            else:
                logger.warning(f"Webhook {webhook_delivery.webhook_id} delivery failed "
                             f"(status: {response.status_code}, time: {response_time_ms}ms)")
            
            return success
            
        except httpx.TimeoutException as e:
            error_msg = f"Timeout delivering webhook: {str(e)}"
            logger.error(f"Webhook {webhook_delivery.webhook_id}: {error_msg}")
            
            # Record failed attempt
            self.repository.record_webhook_attempt(
                delivery_id=delivery_id,
                error_message=error_msg
            )
            
            # Create attempt record for timeout
            attempt.error_type = "TimeoutException"
            attempt.error_message = error_msg
            attempt.duration_ms = int((datetime.utcnow() - attempt_start).total_seconds() * 1000)
            self.repository.create_webhook_attempt(attempt)
            
            return False
            
        except httpx.RequestError as e:
            error_msg = f"Request error delivering webhook: {str(e)}"
            logger.error(f"Webhook {webhook_delivery.webhook_id}: {error_msg}")
            
            # Record failed attempt
            self.repository.record_webhook_attempt(
                delivery_id=delivery_id,
                error_message=error_msg
            )
            
            # Create attempt record for request error
            attempt.error_type = "RequestError"
            attempt.error_message = error_msg
            attempt.duration_ms = int((datetime.utcnow() - attempt_start).total_seconds() * 1000)
            self.repository.create_webhook_attempt(attempt)
            
            return False
            
        except Exception as e:
            error_msg = f"Unexpected error delivering webhook: {str(e)}"
            logger.error(f"Webhook {webhook_delivery.webhook_id}: {error_msg}")
            
            # Record failed attempt
            self.repository.record_webhook_attempt(
                delivery_id=delivery_id,
                error_message=error_msg
            )
            
            # Create attempt record for unexpected error
            attempt.error_type = "UnexpectedError"
            attempt.error_message = error_msg
            attempt.duration_ms = int((datetime.utcnow() - attempt_start).total_seconds() * 1000)
            self.repository.create_webhook_attempt(attempt)
            
            return False
    
    def get_webhook_status(self, webhook_id: str) -> Optional[Dict[str, Any]]:
        """
        Get webhook delivery status
        
        Args:
            webhook_id: Webhook identifier
            
        Returns:
            Dictionary with webhook status information
        """
        webhook_delivery = self.repository.get_webhook_delivery_by_webhook_id(webhook_id)
        if not webhook_delivery:
            return None
        
        # Get attempt summary
        attempt_summary = self.repository.get_webhook_attempts_summary(webhook_delivery.id)
        
        # Combine webhook data with attempt summary
        status_data = webhook_delivery.to_dict()
        status_data.update({
            "attempt_summary": attempt_summary,
            "is_ready_for_retry": webhook_delivery.is_ready_for_retry(),
            "is_expired": webhook_delivery.is_expired(),
            "should_give_up": webhook_delivery.should_give_up()
        })
        
        return status_data
    
    def cancel_webhook(self, webhook_id: str) -> bool:
        """
        Cancel webhook delivery
        
        Args:
            webhook_id: Webhook identifier
            
        Returns:
            True if successfully cancelled, False otherwise
        """
        webhook_delivery = self.repository.get_webhook_delivery_by_webhook_id(webhook_id)
        if not webhook_delivery:
            return False
        
        success = self.repository.cancel_webhook(webhook_delivery.id)
        if success:
            logger.info(f"Cancelled webhook {webhook_id}")
        
        return success
    
    def get_webhook_statistics(
        self, 
        since_hours: int = 24,
        event_type: Optional[WebhookEventTypeEnum] = None
    ) -> Dict[str, Any]:
        """
        Get webhook delivery statistics
        
        Args:
            since_hours: Hours back to include in statistics
            event_type: Filter by event type
            
        Returns:
            Dictionary with statistics
        """
        since_time = datetime.utcnow() - timedelta(hours=since_hours)
        return self.repository.get_webhook_statistics(since=since_time, event_type=event_type)
    
    async def process_pending_webhooks(self, batch_size: int = 10) -> int:
        """
        Process pending webhooks and schedule them for delivery
        
        Args:
            batch_size: Number of webhooks to process in one batch
            
        Returns:
            Number of webhooks processed
        """
        pending_webhooks = self.repository.get_pending_webhooks(limit=batch_size)
        
        processed_count = 0
        
        for webhook in pending_webhooks:
            try:
                if await self.schedule_webhook_delivery(webhook):
                    processed_count += 1
            except Exception as e:
                logger.error(f"Failed to process pending webhook {webhook.webhook_id}: {e}")
        
        if processed_count > 0:
            logger.info(f"Processed {processed_count} pending webhooks")
        
        return processed_count
    
    def cleanup_expired_webhooks(self) -> int:
        """
        Mark expired webhooks and return count
        
        Returns:
            Number of webhooks marked as expired
        """
        count = self.repository.mark_expired_webhooks()
        if count > 0:
            logger.info(f"Marked {count} webhooks as expired")
        return count
    
    def cleanup_old_webhooks(self, older_than_days: int = 30) -> int:
        """
        Clean up old webhook records
        
        Args:
            older_than_days: Delete webhooks older than this many days
            
        Returns:
            Number of webhook records deleted
        """
        count = self.repository.cleanup_old_webhooks(older_than_days)
        if count > 0:
            logger.info(f"Cleaned up {count} old webhook records")
        return count


# Global service instance
webhook_delivery_service = WebhookDeliveryService()