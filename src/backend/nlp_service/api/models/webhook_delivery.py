"""
Webhook Delivery Model
Database model for tracking webhook deliveries with retry logic and status
"""

import uuid
from datetime import datetime, timedelta
from typing import Dict, Any, Optional, List
from sqlalchemy import (
    Column, String, Integer, DateTime, Text, JSONB, Boolean, 
    Enum as SQLEnum, ForeignKey, Index
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
import enum

from api.database.connection import Base


class WebhookStatusEnum(enum.Enum):
    """Webhook delivery status enum"""
    PENDING = "pending"
    SENDING = "sending"
    DELIVERED = "delivered"
    FAILED = "failed"
    EXPIRED = "expired"
    CANCELLED = "cancelled"


class WebhookEventTypeEnum(enum.Enum):
    """Webhook event type enum"""
    AUDIO_PROCESSING_COMPLETED = "audio_processing_completed"
    AUDIO_PROCESSING_FAILED = "audio_processing_failed"
    BATCH_PROCESSING_COMPLETED = "batch_processing_completed"
    SYSTEM_NOTIFICATION = "system_notification"


class WebhookDelivery(Base):
    """
    Model for tracking webhook deliveries
    Stores delivery attempts, status, and retry information
    """
    __tablename__ = 'webhook_deliveries'
    
    # Primary key
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    
    # Webhook identification
    webhook_id = Column(String(255), nullable=False, index=True)  # Unique webhook identifier
    event_type = Column(SQLEnum(WebhookEventTypeEnum), nullable=False, index=True)
    
    # Target information
    target_url = Column(Text, nullable=False)
    http_method = Column(String(10), default='POST', nullable=False)
    
    # Content
    payload = Column(JSONB, nullable=False)  # Webhook payload
    headers = Column(JSONB, nullable=True)   # Custom headers
    
    # Delivery tracking
    status = Column(SQLEnum(WebhookStatusEnum), default=WebhookStatusEnum.PENDING, nullable=False, index=True)
    attempt_count = Column(Integer, default=0, nullable=False)
    max_attempts = Column(Integer, default=3, nullable=False)
    
    # Timing
    scheduled_at = Column(DateTime, default=func.now(), nullable=False)
    next_attempt_at = Column(DateTime, default=func.now(), nullable=False, index=True)
    first_attempt_at = Column(DateTime, nullable=True)
    last_attempt_at = Column(DateTime, nullable=True)
    delivered_at = Column(DateTime, nullable=True)
    expires_at = Column(DateTime, nullable=True, index=True)
    
    # Response tracking
    last_response_status = Column(Integer, nullable=True)
    last_response_body = Column(Text, nullable=True)
    last_response_headers = Column(JSONB, nullable=True)
    last_error_message = Column(Text, nullable=True)
    
    # Retry configuration
    retry_delay_seconds = Column(Integer, default=5, nullable=False)
    backoff_multiplier = Column(Integer, default=2, nullable=False)
    
    # Metadata
    source_task_id = Column(String(255), nullable=True, index=True)  # Link to processing task
    call_analysis_id = Column(UUID(as_uuid=True), nullable=True, index=True)  # Link to call analysis
    created_by = Column(String(255), nullable=True)  # Service/user that created the webhook
    
    # Timestamps
    created_at = Column(DateTime, server_default=func.now(), nullable=False)
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now(), nullable=False)
    
    # Indexes for performance
    __table_args__ = (
        Index('idx_webhook_status_next_attempt', 'status', 'next_attempt_at'),
        Index('idx_webhook_event_type_status', 'event_type', 'status'),
        Index('idx_webhook_source_task', 'source_task_id'),
        Index('idx_webhook_expires_at', 'expires_at'),
        Index('idx_webhook_created_at', 'created_at'),
    )
    
    def __repr__(self) -> str:
        return f"<WebhookDelivery(id={self.id}, webhook_id='{self.webhook_id}', status='{self.status}')>"
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert model to dictionary for API responses"""
        return {
            "id": str(self.id),
            "webhook_id": self.webhook_id,
            "event_type": self.event_type.value if self.event_type else None,
            "target_url": self.target_url,
            "http_method": self.http_method,
            "payload": self.payload,
            "headers": self.headers,
            "status": self.status.value if self.status else None,
            "attempt_count": self.attempt_count,
            "max_attempts": self.max_attempts,
            "scheduled_at": self.scheduled_at.isoformat() if self.scheduled_at else None,
            "next_attempt_at": self.next_attempt_at.isoformat() if self.next_attempt_at else None,
            "first_attempt_at": self.first_attempt_at.isoformat() if self.first_attempt_at else None,
            "last_attempt_at": self.last_attempt_at.isoformat() if self.last_attempt_at else None,
            "delivered_at": self.delivered_at.isoformat() if self.delivered_at else None,
            "expires_at": self.expires_at.isoformat() if self.expires_at else None,
            "last_response_status": self.last_response_status,
            "last_response_body": self.last_response_body,
            "last_response_headers": self.last_response_headers,
            "last_error_message": self.last_error_message,
            "retry_delay_seconds": self.retry_delay_seconds,
            "backoff_multiplier": self.backoff_multiplier,
            "source_task_id": self.source_task_id,
            "call_analysis_id": str(self.call_analysis_id) if self.call_analysis_id else None,
            "created_by": self.created_by,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None
        }
    
    def is_pending(self) -> bool:
        """Check if webhook is pending delivery"""
        return self.status == WebhookStatusEnum.PENDING
    
    def is_ready_for_retry(self) -> bool:
        """Check if webhook is ready for retry attempt"""
        now = datetime.utcnow()
        return (
            self.status in [WebhookStatusEnum.PENDING, WebhookStatusEnum.FAILED] and
            self.next_attempt_at <= now and
            self.attempt_count < self.max_attempts and
            (self.expires_at is None or self.expires_at > now)
        )
    
    def is_expired(self) -> bool:
        """Check if webhook has expired"""
        return self.expires_at is not None and self.expires_at <= datetime.utcnow()
    
    def should_give_up(self) -> bool:
        """Check if we should give up on delivery attempts"""
        return (
            self.attempt_count >= self.max_attempts or
            self.is_expired() or
            self.status in [WebhookStatusEnum.DELIVERED, WebhookStatusEnum.CANCELLED]
        )
    
    def calculate_next_attempt_time(self) -> datetime:
        """Calculate next attempt time using exponential backoff"""
        delay = self.retry_delay_seconds * (self.backoff_multiplier ** self.attempt_count)
        # Cap at 1 hour maximum
        delay = min(delay, 3600)
        return datetime.utcnow() + timedelta(seconds=delay)
    
    def record_attempt(
        self, 
        response_status: Optional[int] = None,
        response_body: Optional[str] = None,
        response_headers: Optional[Dict[str, Any]] = None,
        error_message: Optional[str] = None
    ) -> None:
        """Record a delivery attempt"""
        now = datetime.utcnow()
        
        self.attempt_count += 1
        self.last_attempt_at = now
        
        if self.first_attempt_at is None:
            self.first_attempt_at = now
        
        # Record response details
        self.last_response_status = response_status
        self.last_response_body = response_body
        self.last_response_headers = response_headers
        self.last_error_message = error_message
        
        # Determine if delivery was successful
        if response_status is not None and 200 <= response_status < 300:
            self.status = WebhookStatusEnum.DELIVERED
            self.delivered_at = now
        else:
            # Failed attempt
            if self.should_give_up():
                if self.is_expired():
                    self.status = WebhookStatusEnum.EXPIRED
                else:
                    self.status = WebhookStatusEnum.FAILED
            else:
                # Schedule next retry
                self.status = WebhookStatusEnum.PENDING
                self.next_attempt_at = self.calculate_next_attempt_time()
    
    def mark_as_sending(self) -> None:
        """Mark webhook as currently being sent"""
        self.status = WebhookStatusEnum.SENDING
    
    def cancel(self) -> None:
        """Cancel webhook delivery"""
        self.status = WebhookStatusEnum.CANCELLED
    
    @classmethod
    def create_webhook(
        cls,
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
        created_by: Optional[str] = None,
        http_method: str = 'POST'
    ) -> 'WebhookDelivery':
        """
        Create a new webhook delivery record
        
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
            created_by: Service/user creating the webhook
            http_method: HTTP method to use
            
        Returns:
            WebhookDelivery instance
        """
        now = datetime.utcnow()
        expires_at = None
        
        if expires_in_hours is not None:
            expires_at = now + timedelta(hours=expires_in_hours)
        
        return cls(
            webhook_id=webhook_id,
            event_type=event_type,
            target_url=target_url,
            payload=payload,
            headers=headers or {},
            source_task_id=source_task_id,
            call_analysis_id=call_analysis_id,
            max_attempts=max_attempts,
            retry_delay_seconds=retry_delay_seconds,
            expires_at=expires_at,
            created_by=created_by,
            http_method=http_method,
            next_attempt_at=now  # Ready for immediate delivery
        )


class WebhookAttempt(Base):
    """
    Model for tracking individual webhook delivery attempts
    Provides detailed history of each delivery attempt
    """
    __tablename__ = 'webhook_attempts'
    
    # Primary key
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    
    # Foreign key to webhook delivery
    webhook_delivery_id = Column(UUID(as_uuid=True), ForeignKey('webhook_deliveries.id'), nullable=False, index=True)
    
    # Attempt details
    attempt_number = Column(Integer, nullable=False)
    attempted_at = Column(DateTime, default=func.now(), nullable=False)
    
    # Request details
    request_url = Column(Text, nullable=False)
    request_method = Column(String(10), nullable=False)
    request_headers = Column(JSONB, nullable=True)
    request_body = Column(Text, nullable=True)
    
    # Response details
    response_status = Column(Integer, nullable=True)
    response_headers = Column(JSONB, nullable=True)
    response_body = Column(Text, nullable=True)
    response_time_ms = Column(Integer, nullable=True)
    
    # Error details
    error_type = Column(String(255), nullable=True)
    error_message = Column(Text, nullable=True)
    
    # Timing
    duration_ms = Column(Integer, nullable=True)
    
    # Relationship
    webhook_delivery = relationship("WebhookDelivery", backref="attempts")
    
    # Indexes
    __table_args__ = (
        Index('idx_webhook_attempt_delivery_id', 'webhook_delivery_id'),
        Index('idx_webhook_attempt_attempted_at', 'attempted_at'),
    )
    
    def __repr__(self) -> str:
        return f"<WebhookAttempt(id={self.id}, webhook_delivery_id={self.webhook_delivery_id}, attempt_number={self.attempt_number})>"
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert model to dictionary"""
        return {
            "id": str(self.id),
            "webhook_delivery_id": str(self.webhook_delivery_id),
            "attempt_number": self.attempt_number,
            "attempted_at": self.attempted_at.isoformat() if self.attempted_at else None,
            "request_url": self.request_url,
            "request_method": self.request_method,
            "request_headers": self.request_headers,
            "request_body": self.request_body,
            "response_status": self.response_status,
            "response_headers": self.response_headers,
            "response_body": self.response_body,
            "response_time_ms": self.response_time_ms,
            "error_type": self.error_type,
            "error_message": self.error_message,
            "duration_ms": self.duration_ms
        }
    
    def was_successful(self) -> bool:
        """Check if this attempt was successful"""
        return self.response_status is not None and 200 <= self.response_status < 300