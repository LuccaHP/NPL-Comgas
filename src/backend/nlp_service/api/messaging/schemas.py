"""
Pydantic schemas for messaging system
Defines all message types used in the async processing pipeline
"""

from pydantic import BaseModel, Field, ConfigDict
from typing import Optional, Any, Dict, List
from uuid import UUID
from datetime import datetime
from enum import Enum


class ProcessingStatusEnum(str, Enum):
    """Status values for processing tasks"""
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    FAILED = "failed"
    CANCELLED = "cancelled"


class MessageTypeEnum(str, Enum):
    """Types of messages in the system"""
    AUDIO_PROCESSING = "audio_processing"
    PROCESSING_COMPLETE = "processing_complete"
    PROCESSING_FAILED = "processing_failed"
    WEBHOOK_DELIVERY = "webhook_delivery"


class ExchangeNamesEnum(str, Enum):
    """RabbitMQ exchange names"""
    AUDIO_EVENTS = "audio.events"
    DLX_EVENTS = "dlx.events"


class RoutingKeysEnum(str, Enum):
    """RabbitMQ routing keys"""
    AUDIO_NEW = "audio.new"
    AUDIO_COMPLETED = "audio.done"
    AUDIO_FAILED = "audio.failed"
    DLX_FAILED = "failed"


# ================================
# Base Message Schema
# ================================

class BaseMessage(BaseModel):
    """Base message schema with common fields"""
    model_config = ConfigDict(
        use_enum_values=True,
        validate_assignment=True,
        extra="forbid"
    )
    
    message_id: UUID = Field(description="Unique message identifier")
    message_type: MessageTypeEnum = Field(description="Type of message")
    timestamp: datetime = Field(default_factory=datetime.utcnow, description="Message creation timestamp")
    correlation_id: Optional[UUID] = Field(None, description="Correlation ID for tracking related messages")
    
    # Retry/error handling
    retry_count: int = Field(default=0, ge=0, description="Number of retry attempts")
    max_retries: int = Field(default=3, ge=0, description="Maximum retry attempts allowed")


# ================================
# Processing Task Schemas
# ================================

class ProcessingTaskResponse(BaseModel):
    """Response schema for task creation API"""
    model_config = ConfigDict(
        use_enum_values=True,
        validate_assignment=True
    )
    
    task_id: UUID = Field(description="Unique task identifier")
    status: ProcessingStatusEnum = Field(description="Current processing status")
    message: str = Field(description="Human-readable status message")
    estimated_completion_time: Optional[datetime] = Field(None, description="Estimated completion time")
    webhook_url: Optional[str] = Field(None, description="Webhook URL for status updates")
    
    # Metadata
    created_at: datetime = Field(default_factory=datetime.utcnow, description="Task creation timestamp")
    started_at: Optional[datetime] = Field(None, description="Processing start timestamp")
    completed_at: Optional[datetime] = Field(None, description="Processing completion timestamp")
    
    # Error handling
    error_message: Optional[str] = Field(None, description="Error message if processing failed")
    retry_count: int = Field(default=0, ge=0, description="Number of retry attempts")


class ProcessingStatusResponse(BaseModel):
    """Response schema for status check API"""
    model_config = ConfigDict(
        use_enum_values=True,
        validate_assignment=True
    )
    
    task_id: UUID = Field(description="Task identifier")
    status: ProcessingStatusEnum = Field(description="Current processing status")
    progress_percentage: Optional[int] = Field(None, ge=0, le=100, description="Processing progress (0-100)")
    current_step: Optional[str] = Field(None, description="Current processing step")
    
    # Timestamps
    created_at: datetime = Field(description="Task creation timestamp")
    started_at: Optional[datetime] = Field(None, description="Processing start timestamp")
    completed_at: Optional[datetime] = Field(None, description="Processing completion timestamp")
    estimated_completion_time: Optional[datetime] = Field(None, description="Estimated completion time")
    
    # Results
    results: Optional[Dict[str, Any]] = Field(None, description="Processing results if completed")
    error_message: Optional[str] = Field(None, description="Error message if failed")
    retry_count: int = Field(default=0, ge=0, description="Number of retry attempts")


# ================================
# Audio Processing Messages
# ================================

class AudioProcessingMessage(BaseMessage):
    """Message schema for audio processing tasks"""
    
    message_type: MessageTypeEnum = Field(default=MessageTypeEnum.AUDIO_PROCESSING)
    
    # Task identification
    task_id: UUID = Field(description="Processing task identifier")
    call_analysis_id: UUID = Field(description="Call analysis record ID from database")
    
    # Audio file information
    audio_file_path: str = Field(description="Path to audio file for processing")
    audio_file_name: str = Field(description="Original audio file name")
    audio_file_size: Optional[int] = Field(None, ge=0, description="Audio file size in bytes")
    audio_duration: Optional[float] = Field(None, ge=0, description="Audio duration in seconds")
    audio_format: Optional[str] = Field(None, description="Audio format (mp3, wav, etc.)")
    
    # Processing configuration
    processing_options: Dict[str, Any] = Field(default_factory=dict, description="Processing configuration options")
    priority: int = Field(default=5, ge=1, le=10, description="Processing priority (1=highest, 10=lowest)")
    
    # Client information
    client_id: Optional[str] = Field(None, description="Client identifier for isolation")
    user_id: Optional[str] = Field(None, description="User who initiated the processing")
    
    # Webhook configuration
    webhook_url: Optional[str] = Field(None, description="Webhook URL for status updates")
    webhook_headers: Optional[Dict[str, str]] = Field(None, description="Custom headers for webhook requests")
    
    # Processing requirements
    require_transcription: bool = Field(default=True, description="Whether transcription is required")
    require_sentiment_analysis: bool = Field(default=True, description="Whether sentiment analysis is required")
    require_speaker_identification: bool = Field(default=True, description="Whether speaker identification is required")


class ProcessingCompleteMessage(BaseMessage):
    """Message schema for successful processing completion"""
    
    message_type: MessageTypeEnum = Field(default=MessageTypeEnum.PROCESSING_COMPLETE)
    
    # Task identification
    task_id: UUID = Field(description="Completed task identifier")
    call_analysis_id: UUID = Field(description="Call analysis record ID")
    
    # Processing results
    transcription: Optional[str] = Field(None, description="Audio transcription text")
    sentiment_score: Optional[float] = Field(None, ge=-1.0, le=1.0, description="Sentiment analysis score (-1 to 1)")
    sentiment_label: Optional[str] = Field(None, description="Sentiment classification label")
    speaker_mapping: Optional[Dict[str, Any]] = Field(None, description="Speaker identification results")
    
    # Processing metadata
    processing_duration: float = Field(ge=0, description="Total processing time in seconds")
    processing_steps_completed: List[str] = Field(description="List of completed processing steps")
    audio_duration: Optional[float] = Field(None, ge=0, description="Audio duration in seconds")
    
    # Quality metrics
    transcription_confidence: Optional[float] = Field(None, ge=0, le=1.0, description="Transcription confidence score")
    audio_quality_score: Optional[float] = Field(None, ge=0, le=1.0, description="Audio quality assessment")
    
    # Additional results
    additional_results: Dict[str, Any] = Field(default_factory=dict, description="Additional processing results")


class ProcessingFailedMessage(BaseMessage):
    """Message schema for processing failures"""
    
    message_type: MessageTypeEnum = Field(default=MessageTypeEnum.PROCESSING_FAILED)
    
    # Task identification
    task_id: UUID = Field(description="Failed task identifier")
    call_analysis_id: UUID = Field(description="Call analysis record ID")
    
    # Error information
    error_code: str = Field(description="Error code for categorization")
    error_message: str = Field(description="Detailed error message")
    error_type: str = Field(description="Type of error (validation, processing, timeout, etc.)")
    failed_step: Optional[str] = Field(None, description="Processing step where failure occurred")
    
    # Processing metadata
    processing_duration: float = Field(ge=0, description="Processing time before failure in seconds")
    steps_completed: List[str] = Field(default_factory=list, description="Steps completed before failure")
    
    # Retry information
    is_retryable: bool = Field(description="Whether this error is retryable")
    next_retry_at: Optional[datetime] = Field(None, description="Scheduled time for next retry")
    
    # Debug information
    stack_trace: Optional[str] = Field(None, description="Error stack trace for debugging")
    system_info: Optional[Dict[str, Any]] = Field(None, description="System information at time of failure")


# ================================
# Webhook Delivery Messages
# ================================

class WebhookDeliveryRequest(BaseMessage):
    """Message schema for webhook delivery tasks"""
    
    message_type: MessageTypeEnum = Field(default=MessageTypeEnum.WEBHOOK_DELIVERY)
    
    # Webhook configuration
    webhook_url: str = Field(description="Target webhook URL")
    webhook_method: str = Field(default="POST", description="HTTP method for webhook")
    webhook_headers: Dict[str, str] = Field(default_factory=dict, description="Custom headers for webhook")
    webhook_timeout: int = Field(default=30, ge=1, le=300, description="Webhook timeout in seconds")
    
    # Payload information
    payload: Dict[str, Any] = Field(description="Webhook payload data")
    payload_type: str = Field(description="Type of payload (processing_complete, processing_failed, etc.)")
    
    # Task reference
    original_task_id: UUID = Field(description="Original processing task ID")
    call_analysis_id: UUID = Field(description="Call analysis record ID")
    
    # Delivery configuration
    max_delivery_attempts: int = Field(default=5, ge=1, le=10, description="Maximum delivery attempts")
    retry_backoff_seconds: int = Field(default=60, ge=1, description="Backoff time between retries in seconds")
    
    # Client information
    client_id: Optional[str] = Field(None, description="Client identifier")


# ================================
# Database Update Messages
# ================================

class DatabaseUpdateMessage(BaseModel):
    """Message schema for database update operations"""
    model_config = ConfigDict(
        use_enum_values=True,
        validate_assignment=True
    )
    
    # Record identification
    call_analysis_id: UUID = Field(description="Call analysis record ID to update")
    task_id: Optional[UUID] = Field(None, description="Associated task ID")
    
    # Update fields
    processing_status: Optional[ProcessingStatusEnum] = Field(None, description="New processing status")
    error_message: Optional[str] = Field(None, description="Error message to store")
    retry_count: Optional[int] = Field(None, ge=0, description="New retry count")
    started_at: Optional[datetime] = Field(None, description="Processing start time")
    completed_at: Optional[datetime] = Field(None, description="Processing completion time")
    
    # Results to store
    transcription: Optional[str] = Field(None, description="Transcription text")
    sentiment_score: Optional[float] = Field(None, description="Sentiment analysis score")
    additional_data: Optional[Dict[str, Any]] = Field(None, description="Additional result data")


# ================================
# Error and Monitoring Messages
# ================================

class SystemHealthMessage(BaseModel):
    """Message schema for system health monitoring"""
    model_config = ConfigDict(validate_assignment=True)
    
    service_name: str = Field(description="Name of the service reporting health")
    status: str = Field(description="Health status (healthy, degraded, unhealthy)")
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    
    # Metrics
    queue_lengths: Dict[str, int] = Field(default_factory=dict, description="Current queue lengths")
    processing_rates: Dict[str, float] = Field(default_factory=dict, description="Messages per second rates")
    error_rates: Dict[str, float] = Field(default_factory=dict, description="Error rates by queue")
    
    # Resource usage
    cpu_usage: Optional[float] = Field(None, ge=0, le=100, description="CPU usage percentage")
    memory_usage: Optional[float] = Field(None, ge=0, description="Memory usage in MB")
    disk_usage: Optional[float] = Field(None, ge=0, le=100, description="Disk usage percentage")


class DeadLetterMessage(BaseModel):
    """Message schema for dead letter queue entries"""
    model_config = ConfigDict(validate_assignment=True)
    
    # Original message information
    original_routing_key: str = Field(description="Original routing key")
    original_exchange: str = Field(description="Original exchange name")
    original_message: Dict[str, Any] = Field(description="Original message content")
    
    # Failure information
    failure_reason: str = Field(description="Reason for message being dead-lettered")
    failure_timestamp: datetime = Field(default_factory=datetime.utcnow)
    retry_attempts: int = Field(ge=0, description="Number of retry attempts made")
    
    # Processing history
    processing_history: List[Dict[str, Any]] = Field(default_factory=list, description="History of processing attempts")
    final_error: Optional[str] = Field(None, description="Final error that caused dead-lettering")


# ================================
# Export all schemas
# ================================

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
    "DeadLetterMessage"
]