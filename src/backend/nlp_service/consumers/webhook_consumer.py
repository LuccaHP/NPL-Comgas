import logging
import asyncio
import uuid
from typing import Dict, Any
from datetime import datetime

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
    
    async def start(self) -> None:
        """Start the webhook consumer"""
        logger.info("🚀 Starting webhook consumer...")
        
        try:
            # Connect to RabbitMQ
            await self.client.connect()
            
            # Start consuming messages
            await self.client.consume_messages(
                queue_name="webhook.delivery",
                callback=self.process_webhook_message,
                consumer_tag=self.consumer_tag,
                auto_ack=False
            )
            
            self.running = True
            logger.info("✅ Webhook consumer started successfully")
            
            # Keep running until stopped
            while self.running:
                await asyncio.sleep(1)
                
        except Exception as e:
            logger.error(f"❌ Failed to start webhook consumer: {e}")
            raise
    
    async def stop(self) -> None:
        """Stop the webhook consumer"""
        logger.info("🛑 Stopping webhook consumer...")
        
        self.running = False
        
        try:
            # Cancel consumer
            if self.client.connection and not self.client.connection.is_closed:
                await self.client.cancel_consumer(self.consumer_tag)
            
            # Disconnect from RabbitMQ
            await self.client.disconnect()
            
            logger.info("✅ Webhook consumer stopped successfully")
            
        except Exception as e:
            logger.error(f"❌ Error stopping webhook consumer: {e}")
    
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
    
    async def health_check(self) -> Dict[str, Any]:
        """
        Check the health of the webhook consumer
        
        Returns:
            Dict with health status information
        """
        
        health_data = {
            "service": "webhook_consumer",
            "status": "healthy" if self.running else "stopped",
            "consumer_tag": self.consumer_tag,
            "timestamp": datetime.utcnow().isoformat()
        }
        
        # Check RabbitMQ connection
        try:
            if self.client.connection and not self.client.connection.is_closed:
                health_data["rabbitmq"] = {"status": "connected"}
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