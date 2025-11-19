"""
RabbitMQ client for async messaging system
Provides connection management, topology setup, and message publishing/consuming
"""

import pika
import json
import logging
import os
from typing import Optional, Dict, Any, Callable
from uuid import uuid4
from datetime import datetime
from contextlib import contextmanager

from .schemas import (
    ExchangeNamesEnum,
    RoutingKeysEnum,
    BaseMessage,
    DeadLetterMessage
)

logger = logging.getLogger(__name__)


class RabbitMQClient:
    """
    RabbitMQ client with connection pooling and topology management
    """
    
    def __init__(self):
        self.connection = None
        self.channel = None
        self.connection_params = None
        self._setup_connection_params()
    
    def _setup_connection_params(self):
        """Setup connection parameters from environment variables"""
        self.connection_params = pika.ConnectionParameters(
            host=os.getenv('RABBITMQ_HOST', 'rabbitmq'),
            port=int(os.getenv('RABBITMQ_PORT', 5672)),
            virtual_host=os.getenv('RABBITMQ_VHOST', '/'),
            credentials=pika.PlainCredentials(
                username=os.getenv('RABBITMQ_USER', 'admin'),
                password=os.getenv('RABBITMQ_PASSWORD', 'admin123')
            ),
            heartbeat=600,  # Keep connection alive
            blocked_connection_timeout=300,  # 5 minutes timeout
        )
    
    def connect(self) -> bool:
        """
        Establish connection to RabbitMQ server
        Returns True if successful, False otherwise
        """
        try:
            if self.connection and not self.connection.is_closed:
                return True
                
            self.connection = pika.BlockingConnection(self.connection_params)
            self.channel = self.connection.channel()
            
            # Configure QoS for fair dispatching
            self.channel.basic_qos(
                prefetch_count=int(os.getenv('WORKER_PREFETCH_COUNT', 1))
            )
            
            logger.info("✓ Connected to RabbitMQ successfully")
            return True
            
        except Exception as e:
            logger.error(f"✗ Failed to connect to RabbitMQ: {e}")
            return False
    
    def disconnect(self):
        """Close RabbitMQ connection"""
        try:
            if self.channel and not self.channel.is_closed:
                self.channel.close()
            if self.connection and not self.connection.is_closed:
                self.connection.close()
            logger.info("✓ Disconnected from RabbitMQ")
        except Exception as e:
            logger.warning(f"Error during disconnect: {e}")
    
    @contextmanager
    def ensure_connection(self):
        """Context manager to ensure connection is available"""
        connected = self.connect()
        if not connected:
            raise ConnectionError("Failed to connect to RabbitMQ")
        
        try:
            yield self.channel
        finally:
            # Keep connection open for reuse, don't close after each operation
            pass
    
    def setup_topology(self) -> bool:
        """
        Setup RabbitMQ topology (exchanges, queues, bindings)
        Must be called before publishing or consuming messages
        """
        try:
            with self.ensure_connection() as channel:
                # 1. Declare Dead Letter Exchange first
                channel.exchange_declare(
                    exchange=ExchangeNamesEnum.DLX_EVENTS,
                    exchange_type='direct',
                    durable=True
                )
                logger.info(f"✓ Exchange declared: {ExchangeNamesEnum.DLX_EVENTS}")
                
                # 2. Declare Dead Letter Queue
                channel.queue_declare(
                    queue='dead.letter.queue',
                    durable=True,
                    arguments={
                        'x-message-ttl': 7 * 24 * 60 * 60 * 1000,  # 7 days TTL
                    }
                )
                
                # 3. Bind DLQ to DLX
                channel.queue_bind(
                    exchange=ExchangeNamesEnum.DLX_EVENTS,
                    queue='dead.letter.queue',
                    routing_key=RoutingKeysEnum.DLX_FAILED
                )
                logger.info("✓ DLQ declared: dead.letter.queue")
                
                # 4. Declare main exchange
                channel.exchange_declare(
                    exchange=ExchangeNamesEnum.AUDIO_EVENTS,
                    exchange_type='topic',
                    durable=True
                )
                logger.info(f"✓ Exchange declared: {ExchangeNamesEnum.AUDIO_EVENTS}")
                
                # 5. Declare and bind processing queues
                self._declare_queue_with_dlx(
                    channel=channel,
                    queue_name='audio.processing',
                    routing_key=RoutingKeysEnum.AUDIO_NEW,
                    max_retries=3
                )
                
                self._declare_queue_with_dlx(
                    channel=channel,
                    queue_name='audio.completed',
                    routing_key=RoutingKeysEnum.AUDIO_COMPLETED,
                    max_retries=3
                )
                
                self._declare_queue_with_dlx(
                    channel=channel,
                    queue_name='audio.failed',
                    routing_key=RoutingKeysEnum.AUDIO_FAILED,
                    max_retries=1  # Failed messages should go to DLQ quickly
                )
                
                logger.info("✓ RabbitMQ topology setup complete")
                return True
                
        except Exception as e:
            logger.error(f"✗ Failed to setup topology: {e}")
            return False
    
    def _declare_queue_with_dlx(self, channel, queue_name: str, routing_key: str, max_retries: int = 3):
        """
        Declare queue with Dead Letter Exchange configuration
        """
        queue_args = {
            'x-dead-letter-exchange': ExchangeNamesEnum.DLX_EVENTS,
            'x-dead-letter-routing-key': RoutingKeysEnum.DLX_FAILED,
            'x-max-retries': max_retries,
        }
        
        # Declare queue
        channel.queue_declare(
            queue=queue_name,
            durable=True,
            arguments=queue_args
        )
        
        # Bind to exchange
        channel.queue_bind(
            exchange=ExchangeNamesEnum.AUDIO_EVENTS,
            queue=queue_name,
            routing_key=routing_key
        )
        
        logger.info(f"✓ Queue declared and bound: {queue_name}")
    
    def publish_message(
        self,
        routing_key: str,
        message: Dict[str, Any],
        exchange: str = ExchangeNamesEnum.AUDIO_EVENTS,
        priority: int = 5,
        persistent: bool = True
    ) -> bool:
        """
        Publish message to RabbitMQ exchange
        
        Args:
            routing_key: Message routing key
            message: Message payload (will be JSON serialized)
            exchange: Target exchange name
            priority: Message priority (1-10, higher = more priority)
            persistent: Whether message should survive broker restarts
            
        Returns:
            True if message published successfully, False otherwise
        """
        try:
            with self.ensure_connection() as channel:
                # Add metadata to message
                if isinstance(message, dict):
                    message.update({
                        'published_at': datetime.utcnow().isoformat(),
                        'publisher': 'nlp_service'
                    })
                
                # Serialize message
                body = json.dumps(message, default=str)
                
                # Message properties
                properties = pika.BasicProperties(
                    delivery_mode=2 if persistent else 1,  # 2 = persistent
                    priority=priority,
                    message_id=str(uuid4()),
                    timestamp=int(datetime.utcnow().timestamp()),
                    content_type='application/json',
                    headers={
                        'source': 'nlp_service',
                        'routing_key': routing_key
                    }
                )
                
                # Publish message
                channel.basic_publish(
                    exchange=exchange,
                    routing_key=routing_key,
                    body=body,
                    properties=properties,
                    mandatory=True  # Return message if can't be routed
                )
                
                logger.debug(f"✓ Published message to {exchange}/{routing_key}")
                return True
                
        except Exception as e:
            logger.error(f"✗ Failed to publish message: {e}")
            return False
    
    def consume_messages(
        self,
        queue_name: str,
        callback: Callable,
        auto_ack: bool = False,
        consumer_tag: Optional[str] = None
    ) -> bool:
        """
        Start consuming messages from a queue
        
        Args:
            queue_name: Queue to consume from
            callback: Function to handle messages (channel, method, properties, body)
            auto_ack: Whether to auto-acknowledge messages
            consumer_tag: Unique consumer identifier
            
        Returns:
            True if consumer setup successfully, False otherwise
        """
        try:
            with self.ensure_connection() as channel:
                
                def wrapper_callback(ch, method, properties, body):
                    """Wrapper to add error handling and logging"""
                    try:
                        # Parse JSON message
                        message = json.loads(body)
                        
                        # Add metadata
                        metadata = {
                            'queue': queue_name,
                            'routing_key': method.routing_key,
                            'exchange': method.exchange,
                            'delivery_tag': method.delivery_tag,
                            'redelivered': method.redelivered,
                            'message_id': properties.message_id,
                            'timestamp': properties.timestamp
                        }
                        
                        # Call actual callback
                        result = callback(ch, method, properties, message, metadata)
                        
                        # Auto-ack if successful and not already acked
                        if not auto_ack and result is not False:
                            ch.basic_ack(delivery_tag=method.delivery_tag)
                            
                    except json.JSONDecodeError as e:
                        logger.error(f"✗ Invalid JSON in message: {e}")
                        # Reject and don't requeue invalid JSON
                        if not auto_ack:
                            ch.basic_nack(delivery_tag=method.delivery_tag, requeue=False)
                    
                    except Exception as e:
                        logger.error(f"✗ Error processing message: {e}")
                        # Reject and requeue for retry
                        if not auto_ack:
                            ch.basic_nack(delivery_tag=method.delivery_tag, requeue=True)
                
                # Setup consumer
                channel.basic_consume(
                    queue=queue_name,
                    on_message_callback=wrapper_callback,
                    auto_ack=auto_ack,
                    consumer_tag=consumer_tag
                )
                
                logger.info(f"✓ Started consuming from {queue_name}")
                
                # Start consuming
                channel.start_consuming()
                return True
                
        except KeyboardInterrupt:
            logger.info("✓ Consumer stopped by user")
            if self.channel:
                self.channel.stop_consuming()
            return True
            
        except Exception as e:
            logger.error(f"✗ Failed to consume messages: {e}")
            return False
    
    def get_queue_info(self, queue_name: str) -> Optional[Dict[str, Any]]:
        """
        Get information about a queue (message count, consumer count, etc.)
        """
        try:
            with self.ensure_connection() as channel:
                method = channel.queue_declare(queue=queue_name, passive=True)
                return {
                    'queue': queue_name,
                    'message_count': method.method.message_count,
                    'consumer_count': method.method.consumer_count
                }
        except Exception as e:
            logger.error(f"✗ Failed to get queue info: {e}")
            return None
    
    def purge_queue(self, queue_name: str) -> bool:
        """
        Remove all messages from a queue
        USE WITH CAUTION - only for testing/debugging
        """
        try:
            with self.ensure_connection() as channel:
                channel.queue_purge(queue=queue_name)
                logger.warning(f"⚠️ Purged all messages from {queue_name}")
                return True
        except Exception as e:
            logger.error(f"✗ Failed to purge queue: {e}")
            return False
    
    def health_check(self) -> Dict[str, Any]:
        """
        Check RabbitMQ connection health and return status
        """
        try:
            connected = self.connect()
            if not connected:
                return {
                    'status': 'unhealthy',
                    'error': 'Cannot connect to RabbitMQ',
                    'timestamp': datetime.utcnow().isoformat()
                }
            
            # Test basic operations
            with self.ensure_connection() as channel:
                # Try to declare a temporary queue to test functionality
                result = channel.queue_declare(queue='', exclusive=True)
                temp_queue = result.method.queue
                channel.queue_delete(queue=temp_queue)
                
                return {
                    'status': 'healthy',
                    'connection': 'ok',
                    'channel': 'ok',
                    'timestamp': datetime.utcnow().isoformat()
                }
                
        except Exception as e:
            return {
                'status': 'unhealthy',
                'error': str(e),
                'timestamp': datetime.utcnow().isoformat()
            }


# Global instance
rabbitmq_client = RabbitMQClient()


def get_rabbitmq_client() -> RabbitMQClient:
    """
    Get the global RabbitMQ client instance
    """
    return rabbitmq_client


def ensure_topology_setup():
    """
    Ensure RabbitMQ topology is setup
    Call this at application startup
    """
    success = rabbitmq_client.setup_topology()
    if not success:
        logger.warning("⚠️ RabbitMQ topology setup failed - running in degraded mode")
    return success