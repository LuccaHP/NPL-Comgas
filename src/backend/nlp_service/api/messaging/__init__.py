"""
Messaging package for async processing system
"""

from .schemas import (
    # Enums
    ProcessingStatusEnum,
    MessageTypeEnum,
    ExchangeNamesEnum,
    RoutingKeysEnum,
    
    # Base schemas
    BaseMessage,
    
    # API response schemas
    ProcessingTaskResponse,
    ProcessingStatusResponse,
    
    # Processing messages
    AudioProcessingMessage,
    ProcessingCompleteMessage,
    ProcessingFailedMessage,
    
    # Webhook messages
    WebhookDeliveryRequest,
    
    # System messages
    DatabaseUpdateMessage,
    SystemHealthMessage,
    DeadLetterMessage
)

from .rabbitmq_client import (
    RabbitMQClient,
    rabbitmq_client,
    get_rabbitmq_client,
    ensure_topology_setup
)

__all__ = [
    # Enums
    "ProcessingStatusEnum",
    "MessageTypeEnum",
    "ExchangeNamesEnum", 
    "RoutingKeysEnum",
    
    # Base schemas
    "BaseMessage",
    
    # API response schemas
    "ProcessingTaskResponse",
    "ProcessingStatusResponse",
    
    # Processing messages
    "AudioProcessingMessage",
    "ProcessingCompleteMessage",
    "ProcessingFailedMessage",
    
    # Webhook messages
    "WebhookDeliveryRequest",
    
    # System messages
    "DatabaseUpdateMessage",
    "SystemHealthMessage", 
    "DeadLetterMessage",
    
    # RabbitMQ client
    "RabbitMQClient",
    "rabbitmq_client",
    "get_rabbitmq_client",
    "ensure_topology_setup"
]