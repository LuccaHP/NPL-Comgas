"""
Webhook delivery consumer
Handles webhook delivery tasks from RabbitMQ queues using the webhook delivery service
"""

import logging
import asyncio
import json
import uuid
from typing import Dict, Any, Optional
from datetime import datetime, timedelta

from api.messaging import (
    rabbitmq_client,
    WebhookDeliveryRequest,
    RoutingKeysEnum
)
from api.services.webhook_service import webhook_delivery_service

logger = logging.getLogger(__name__)


class WebhookConsumer:
    """
    Consumer for webhook delivery tasks
    Processes webhook notifications using the webhook delivery service
    """
    
    def __init__(self):
        self.client = rabbitmq_client
        self.consumer_tag = f"webhook_delivery_{datetime.utcnow().strftime('%Y%m%d_%H%M%S')}"
        self.running = False
    
    async def process_webhook_message(
        self,
        channel,
        method,
        properties,
        message: Dict[str, Any],
        metadata: Dict[str, Any]
    ) -> bool:
        """
        Process a single webhook delivery message using the webhook delivery service
        
        Args:
            channel: RabbitMQ channel
            method: Delivery method
            properties: Message properties
            message: Parsed message content
            metadata: Message metadata
            
        Returns:
            True if processed successfully, False if should be retried
        """
        
        webhook_id = None
        delivery_id = None
        
        try:
            # Parse the webhook delivery request
            webhook_msg = WebhookDeliveryRequest.model_validate(message)
            webhook_id = webhook_msg.webhook_id
            delivery_id = webhook_msg.delivery_id
            
            logger.info(f"🔄 Processing webhook delivery: {webhook_id} (delivery_id: {delivery_id})")
            
            # Use the webhook delivery service to deliver the webhook
            async with webhook_delivery_service:
                success = await webhook_delivery_service.deliver_webhook(uuid.UUID(delivery_id))
            
            if success:
                logger.info(f"✅ Webhook delivered successfully: {webhook_id}")
                return True
            else:
                logger.warning(f"⚠️ Webhook delivery failed: {webhook_id} - retry logic handled by service")
                return True  # ACK the message since retry logic is handled by the service
                    
        except Exception as e:
            logger.error(f"❌ Error processing webhook message {webhook_id}: {e}")
            
            # For parsing errors or other non-delivery issues, don't retry
            return True  # ACK to prevent infinite retries
    
    async def consume_webhooks(self):
        """
        Main webhook consumption loop
        Connects to RabbitMQ and processes webhook delivery messages
        """
        
        logger.info(f"🚀 Starting webhook delivery consumer: {self.consumer_tag}")
        
        try:
            # Connect to RabbitMQ
            await self.client.connect()
            logger.info("📡 Connected to RabbitMQ for webhook delivery")
            
            # Setup message topology
            await self.client.setup_topology()
            logger.info("🏗️ Message topology configured")
            
            # Start consuming
            self.running = True
            
            await self.client.consume_messages(
                queue_name='webhook.delivery',
                callback=self.process_webhook_message,
                consumer_tag=self.consumer_tag,
                auto_ack=False
            )
            
        except Exception as e:
            logger.error(f"❌ Error in webhook consumer: {e}")
            raise
        
        finally:
            if self.client:
                await self.client.disconnect()
                logger.info("📡 Disconnected from RabbitMQ")
    
    async def start(self):
        """Start the webhook consumer"""
        self.running = True
        await self.consume_webhooks()
    
    async def stop(self):
        """Stop the webhook consumer"""
        logger.info("🛑 Stopping webhook delivery consumer...")
        self.running = False
    
    async def health_check(self) -> Dict[str, Any]:
        """
        Perform health check on webhook consumer
        
        Returns:
            Dict with health status
        """
        
        health_data = {
            "service": "webhook_consumer",
            "status": "healthy" if self.running else "stopped",
            "consumer_tag": self.consumer_tag,
            "timestamp": datetime.utcnow().isoformat()
        }
        
        try:
            # Check RabbitMQ connection
            if self.client:
                rabbitmq_health = await self.client.health_check()
                health_data["rabbitmq"] = rabbitmq_health
            else:
                health_data["rabbitmq"] = {"status": "not_connected"}
        except Exception as e:
            health_data["rabbitmq"] = {"status": "error", "error": str(e)}
        
        return health_data


# Consumer management functions for running as standalone service
async def run_webhook_consumer():
    """Run webhook consumer as standalone service"""
    consumer = WebhookConsumer()
    
    try:
        await consumer.start()
    except KeyboardInterrupt:
        logger.info("👋 Webhook consumer stopped by user")
    except Exception as e:
        logger.error(f"❌ Webhook consumer failed: {e}")
        raise
    finally:
        await consumer.stop()


if __name__ == "__main__":
    # Run consumer when script is executed directly
    asyncio.run(run_webhook_consumer())

import logging
import asyncio
import json
import uuid
from typing import Dict, Any, Optional
from datetime import datetime, timedelta

from api.messaging import (
    rabbitmq_client,
    WebhookDeliveryRequest,
    RoutingKeysEnum
)
from api.services.webhook_service import webhook_delivery_service

logger = logging.getLogger(__name__)


class WebhookConsumer:
    """
    Consumer for webhook delivery tasks
    Processes webhook notifications using the webhook delivery service
    """
    
    def __init__(self):
        self.client = rabbitmq_client
        self.consumer_tag = f"webhook_delivery_{datetime.utcnow().strftime('%Y%m%d_%H%M%S')}"
        self.running = False
    
    async def process_webhook_message(
        self,
        channel,
        method,
        properties,
        message: Dict[str, Any],
        metadata: Dict[str, Any]
    ) -> bool:
        """
        Process a single webhook delivery message using the webhook delivery service
        
        Args:
            channel: RabbitMQ channel
            method: Delivery method
            properties: Message properties
            message: Parsed message content
            metadata: Message metadata
            
        Returns:
            True if processed successfully, False if should be retried
        """
        
        webhook_id = None
        delivery_id = None
        
        try:
            # Parse the webhook delivery request
            webhook_msg = WebhookDeliveryRequest.model_validate(message)
            webhook_id = webhook_msg.webhook_id
            delivery_id = webhook_msg.delivery_id
            
            logger.info(f"🔄 Processing webhook delivery: {webhook_id} (delivery_id: {delivery_id})")
            
            # Use the webhook delivery service to deliver the webhook
            async with webhook_delivery_service:
                success = await webhook_delivery_service.deliver_webhook(uuid.UUID(delivery_id))
            
            if success:
                logger.info(f"✅ Webhook delivered successfully: {webhook_id}")
                return True
            else:
                logger.warning(f"⚠️ Webhook delivery failed: {webhook_id} - retry logic handled by service")
                return True  # ACK the message since retry logic is handled by the service
                    
        except Exception as e:
            logger.error(f"❌ Error processing webhook message {webhook_id}: {e}")
            
            # For parsing errors or other non-delivery issues, don't retry
            return True  # ACK to prevent infinite retries
    
    async def _deliver_webhook(self, webhook_msg: WebhookDeliveryRequest) -> Dict[str, Any]:
        """
        Attempt to deliver a webhook
        
        Args:
            webhook_msg: Webhook delivery request
            
        Returns:
            Dict with success status and error details
        """
        
        try:
            # Ensure HTTP client is initialized
            if not self.http_client:
                self.http_client = httpx.AsyncClient(
                    timeout=httpx.Timeout(connect=10.0, read=30.0, write=10.0, pool=5.0)
                )
            
            # Prepare headers
            headers = {
                "Content-Type": "application/json",
                "User-Agent": "AudioProcessor-Webhook/1.0",
                "X-Webhook-ID": str(webhook_msg.message_id),
                "X-Webhook-Timestamp": datetime.utcnow().isoformat(),
                "X-Webhook-Payload-Type": webhook_msg.payload_type,
                **webhook_msg.webhook_headers
            }
            
            # Add signature if configured (security enhancement)
            if hasattr(webhook_msg, 'webhook_secret') and webhook_msg.webhook_secret:
                signature = self._generate_webhook_signature(webhook_msg.payload, webhook_msg.webhook_secret)
                headers["X-Webhook-Signature"] = signature
            
            # Prepare payload
            payload_json = json.dumps(webhook_msg.payload, default=str)
            
            # Make HTTP request
            response = await self.http_client.request(
                method=webhook_msg.webhook_method,
                url=webhook_msg.webhook_url,
                headers=headers,
                content=payload_json,
                timeout=webhook_msg.webhook_timeout
            )
            
            # Check response status
            if 200 <= response.status_code < 300:
                logger.debug(f"✅ Webhook delivered: {response.status_code} {response.reason_phrase}")
                return {
                    "success": True,
                    "status_code": response.status_code,
                    "response_body": response.text[:1000],  # Limit log size
                    "response_time": response.elapsed.total_seconds() if hasattr(response, 'elapsed') else None
                }
            else:
                error_msg = f"HTTP {response.status_code}: {response.reason_phrase}"
                logger.warning(f"⚠️ Webhook delivery failed: {error_msg}")
                
                # Determine if error is retryable
                is_retryable = self._is_retryable_status_code(response.status_code)
                
                return {
                    "success": False,
                    "error": error_msg,
                    "status_code": response.status_code,
                    "response_body": response.text[:1000],
                    "is_retryable": is_retryable
                }
                
        except httpx.TimeoutException as e:
            logger.warning(f"⚠️ Webhook delivery timeout: {e}")
            return {
                "success": False,
                "error": f"Timeout after {webhook_msg.webhook_timeout}s",
                "error_type": "timeout",
                "is_retryable": True
            }
            
        except httpx.ConnectError as e:
            logger.warning(f"⚠️ Webhook delivery connection error: {e}")
            return {
                "success": False,
                "error": f"Connection error: {str(e)}",
                "error_type": "connection",
                "is_retryable": True
            }
            
        except Exception as e:
            logger.error(f"❌ Unexpected error delivering webhook: {e}")
            return {
                "success": False,
                "error": str(e),
                "error_type": "unexpected",
                "is_retryable": False
            }
    
    def _is_retryable_status_code(self, status_code: int) -> bool:
        """Determine if HTTP status code indicates a retryable error"""
        # 4xx client errors are generally not retryable (except rate limiting)
        # 5xx server errors are retryable
        # 429 (rate limiting) is retryable
        if status_code == 429:  # Rate limited
            return True
        elif 400 <= status_code < 500:  # Client errors
            return False
        elif 500 <= status_code < 600:  # Server errors
            return True
        else:
            return False
    
    async def _schedule_retry(
        self,
        webhook_msg: WebhookDeliveryRequest,
        retry_count: int,
        error_message: str
    ):
        """
        Schedule a webhook for retry with exponential backoff
        
        Args:
            webhook_msg: Original webhook message
            retry_count: Current retry attempt number
            error_message: Error from previous attempt
        """
        
        try:
            # Calculate backoff delay (exponential with jitter)
            base_delay = webhook_msg.retry_backoff_seconds
            backoff_delay = base_delay * (2 ** (retry_count - 1))
            
            # Add jitter to prevent thundering herd
            import random
            jitter = random.uniform(0.1, 0.3) * backoff_delay
            total_delay = backoff_delay + jitter
            
            # Cap maximum delay at 30 minutes
            max_delay = 30 * 60
            total_delay = min(total_delay, max_delay)
            
            logger.info(f"⏰ Scheduling webhook retry in {total_delay:.1f}s (attempt {retry_count})")
            
            # Create retry message with updated retry count
            retry_message = webhook_msg.model_copy()
            retry_message.retry_count = retry_count
            retry_message.message_id = retry_message.message_id  # Keep same ID for tracking
            
            # Add retry metadata to payload
            if "retry_info" not in retry_message.payload:
                retry_message.payload["retry_info"] = {}
            
            retry_message.payload["retry_info"].update({
                "retry_count": retry_count,
                "previous_error": error_message,
                "scheduled_at": datetime.utcnow().isoformat(),
                "next_attempt_at": (datetime.utcnow() + timedelta(seconds=total_delay)).isoformat()
            })
            
            # Wait for backoff period
            await asyncio.sleep(total_delay)
            
            # Republish the message for retry
            success = self.client.publish_message(
                routing_key=RoutingKeysEnum.AUDIO_COMPLETED,  # Same queue
                message=retry_message.model_dump(),
                priority=6  # Lower priority for retries
            )
            
            if not success:
                logger.error(f"❌ Failed to schedule webhook retry: {webhook_msg.message_id}")
                
        except Exception as e:
            logger.error(f"❌ Error scheduling webhook retry: {e}")
    
    async def _handle_permanent_failure(
        self,
        webhook_msg: WebhookDeliveryRequest,
        final_error: str
    ):
        """
        Handle webhook that has permanently failed after all retries
        
        Args:
            webhook_msg: Failed webhook message
            final_error: Final error message
        """
        
        try:
            # Log permanent failure
            logger.error(f"💀 Webhook permanently failed: {webhook_msg.message_id} -> {webhook_msg.webhook_url}")
            logger.error(f"   Final error: {final_error}")
            logger.error(f"   Original task: {webhook_msg.original_task_id}")
            
            # Could implement additional failure handling here:
            # - Store in dead letter queue
            # - Send notification to system administrators
            # - Update database with failure status
            # - Trigger alerting system
            
            # For now, just ensure it's logged for monitoring
            failure_record = {
                "webhook_id": str(webhook_msg.message_id),
                "webhook_url": webhook_msg.webhook_url,
                "original_task_id": str(webhook_msg.original_task_id),
                "payload_type": webhook_msg.payload_type,
                "final_error": final_error,
                "attempts_made": webhook_msg.max_delivery_attempts,
                "failed_at": datetime.utcnow().isoformat(),
                "client_id": webhook_msg.client_id
            }
            
            # In a production system, you might want to:
            # - Store this in a database
            # - Send to a monitoring system
            # - Trigger alerts
            logger.error(f"🚨 WEBHOOK_PERMANENT_FAILURE: {json.dumps(failure_record)}")
            
        except Exception as e:
            logger.error(f"❌ Error handling permanent webhook failure: {e}")
    
    def _generate_webhook_signature(self, payload: Dict[str, Any], secret: str) -> str:
        """
        Generate HMAC signature for webhook security
        
        Args:
            payload: Webhook payload
            secret: Webhook secret key
            
        Returns:
            HMAC signature as hex string
        """
        import hmac
        import hashlib
        
        payload_json = json.dumps(payload, sort_keys=True, default=str)
        signature = hmac.new(
            secret.encode('utf-8'),
            payload_json.encode('utf-8'),
            hashlib.sha256
        ).hexdigest()
        
        return f"sha256={signature}"
    
    def start_consuming(self, queue_names: Optional[list] = None):
        """
        Start consuming webhook delivery messages
        
        Args:
            queue_names: List of queue names to consume from. 
                        Defaults to ['audio.completed', 'audio.failed']
        """
        
        if queue_names is None:
            queue_names = ['audio.completed', 'audio.failed']
        
        try:
            logger.info(f"🚀 Starting webhook consumer: {self.consumer_tag}")
            logger.info(f"📥 Consuming from queues: {queue_names}")
            self.running = True
            
            # Start consuming from each queue
            # Note: This is a simplified approach. In production, you might want
            # to use separate consumers or a more sophisticated routing mechanism
            for queue_name in queue_names:
                success = self.client.consume_messages(
                    queue_name=queue_name,
                    callback=self.process_webhook_message,
                    auto_ack=False,
                    consumer_tag=f"{self.consumer_tag}_{queue_name}"
                )
                
                if not success:
                    logger.error(f"❌ Failed to start consuming from {queue_name}")
                    self.running = False
                    return
            
        except KeyboardInterrupt:
            logger.info("🛑 Webhook consumer stopped by user")
            self.stop_consuming()
        except Exception as e:
            logger.error(f"❌ Error in webhook consumer: {e}")
            self.running = False
    
    def stop_consuming(self):
        """Stop consuming messages and cleanup resources"""
        self.running = False
        
        if self.client.channel:
            self.client.channel.stop_consuming()
        
        # Close HTTP client
        if self.http_client:
            asyncio.create_task(self.http_client.aclose())
            self.http_client = None
        
        logger.info("🛑 Webhook consumer stopped")
    
    def health_check(self) -> Dict[str, Any]:
        """Check health of webhook consumer"""
        try:
            # Check RabbitMQ connection
            rabbitmq_health = self.client.health_check()
            
            # Check webhook queues
            queue_statuses = {}
            for queue_name in ['audio.completed', 'audio.failed']:
                queue_info = self.client.get_queue_info(queue_name)
                if queue_info:
                    queue_statuses[queue_name] = {
                        "message_count": queue_info["message_count"],
                        "consumer_count": queue_info["consumer_count"]
                    }
                else:
                    queue_statuses[queue_name] = {"status": "unhealthy"}
            
            overall_status = "healthy"
            if rabbitmq_health["status"] != "healthy":
                overall_status = "unhealthy"
            elif not self.running:
                overall_status = "stopped"
            elif any(q.get("status") == "unhealthy" for q in queue_statuses.values()):
                overall_status = "degraded"
            
            return {
                "service": "webhook_consumer",
                "status": overall_status,
                "running": self.running,
                "consumer_tag": self.consumer_tag,
                "rabbitmq": rabbitmq_health,
                "queues": queue_statuses,
                "http_client_active": self.http_client is not None,
                "timestamp": datetime.utcnow().isoformat()
            }
            
        except Exception as e:
            logger.error(f"❌ Error in webhook consumer health check: {e}")
            return {
                "service": "webhook_consumer",
                "status": "error",
                "error": str(e),
                "timestamp": datetime.utcnow().isoformat()
            }


# Global instance
webhook_consumer = WebhookConsumer()


def get_webhook_consumer() -> WebhookConsumer:
    """Get the global webhook consumer instance"""
    return webhook_consumer