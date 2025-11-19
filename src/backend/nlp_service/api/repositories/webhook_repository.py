"""
Webhook Delivery Repository
Database operations for webhook delivery management
"""

import uuid
from datetime import datetime, timedelta
from typing import Dict, Any, Optional, List
from sqlalchemy.orm import Session
from sqlalchemy import and_, or_, desc, asc

from api.models.webhook_delivery import WebhookDelivery, WebhookAttempt, WebhookStatusEnum, WebhookEventTypeEnum
from api.database.connection import get_database_session


class WebhookDeliveryRepository:
    """Repository for webhook delivery operations"""
    
    def __init__(self):
        self.session = None
    
    def get_session(self) -> Session:
        """Get database session"""
        if self.session is None:
            self.session = get_database_session()
        return self.session
    
    def create_webhook_delivery(self, webhook_delivery: WebhookDelivery) -> WebhookDelivery:
        """Create a new webhook delivery record"""
        session = self.get_session()
        try:
            session.add(webhook_delivery)
            session.commit()
            session.refresh(webhook_delivery)
            return webhook_delivery
        except Exception as e:
            session.rollback()
            raise e
    
    def get_webhook_delivery_by_id(self, delivery_id: uuid.UUID) -> Optional[WebhookDelivery]:
        """Get webhook delivery by ID"""
        session = self.get_session()
        return session.query(WebhookDelivery).filter(WebhookDelivery.id == delivery_id).first()
    
    def get_webhook_delivery_by_webhook_id(self, webhook_id: str) -> Optional[WebhookDelivery]:
        """Get webhook delivery by webhook_id"""
        session = self.get_session()
        return session.query(WebhookDelivery).filter(WebhookDelivery.webhook_id == webhook_id).first()
    
    def get_webhooks_by_task_id(self, task_id: str) -> List[WebhookDelivery]:
        """Get all webhooks for a specific task"""
        session = self.get_session()
        return session.query(WebhookDelivery).filter(WebhookDelivery.source_task_id == task_id).all()
    
    def get_webhooks_by_call_analysis_id(self, call_analysis_id: uuid.UUID) -> List[WebhookDelivery]:
        """Get all webhooks for a specific call analysis"""
        session = self.get_session()
        return session.query(WebhookDelivery).filter(WebhookDelivery.call_analysis_id == call_analysis_id).all()
    
    def get_pending_webhooks(self, limit: int = 100) -> List[WebhookDelivery]:
        """Get webhooks that are ready for delivery"""
        session = self.get_session()
        now = datetime.utcnow()
        
        return session.query(WebhookDelivery).filter(
            and_(
                WebhookDelivery.status.in_([WebhookStatusEnum.PENDING, WebhookStatusEnum.FAILED]),
                WebhookDelivery.next_attempt_at <= now,
                WebhookDelivery.attempt_count < WebhookDelivery.max_attempts,
                or_(
                    WebhookDelivery.expires_at.is_(None),
                    WebhookDelivery.expires_at > now
                )
            )
        ).order_by(asc(WebhookDelivery.next_attempt_at)).limit(limit).all()
    
    def get_expired_webhooks(self, limit: int = 100) -> List[WebhookDelivery]:
        """Get webhooks that have expired"""
        session = self.get_session()
        now = datetime.utcnow()
        
        return session.query(WebhookDelivery).filter(
            and_(
                WebhookDelivery.expires_at <= now,
                WebhookDelivery.status != WebhookStatusEnum.EXPIRED
            )
        ).limit(limit).all()
    
    def get_failed_webhooks(
        self, 
        since: Optional[datetime] = None,
        limit: int = 100
    ) -> List[WebhookDelivery]:
        """Get webhooks that failed delivery"""
        session = self.get_session()
        
        query = session.query(WebhookDelivery).filter(
            WebhookDelivery.status == WebhookStatusEnum.FAILED
        )
        
        if since:
            query = query.filter(WebhookDelivery.last_attempt_at >= since)
        
        return query.order_by(desc(WebhookDelivery.last_attempt_at)).limit(limit).all()
    
    def get_webhook_statistics(
        self, 
        since: Optional[datetime] = None,
        event_type: Optional[WebhookEventTypeEnum] = None
    ) -> Dict[str, Any]:
        """Get webhook delivery statistics"""
        session = self.get_session()
        
        base_query = session.query(WebhookDelivery)
        
        if since:
            base_query = base_query.filter(WebhookDelivery.created_at >= since)
        
        if event_type:
            base_query = base_query.filter(WebhookDelivery.event_type == event_type)
        
        # Count by status
        stats = {}
        for status in WebhookStatusEnum:
            count = base_query.filter(WebhookDelivery.status == status).count()
            stats[status.value] = count
        
        # Total counts
        stats['total'] = base_query.count()
        stats['successful'] = stats.get('delivered', 0)
        stats['unsuccessful'] = stats.get('failed', 0) + stats.get('expired', 0)
        
        # Success rate
        if stats['total'] > 0:
            stats['success_rate'] = stats['successful'] / stats['total']
        else:
            stats['success_rate'] = 0.0
        
        return stats
    
    def update_webhook_delivery(self, webhook_delivery: WebhookDelivery) -> WebhookDelivery:
        """Update webhook delivery record"""
        session = self.get_session()
        try:
            session.merge(webhook_delivery)
            session.commit()
            return webhook_delivery
        except Exception as e:
            session.rollback()
            raise e
    
    def mark_webhook_as_sending(self, delivery_id: uuid.UUID) -> bool:
        """Mark webhook as currently being sent"""
        session = self.get_session()
        try:
            webhook = session.query(WebhookDelivery).filter(WebhookDelivery.id == delivery_id).first()
            if webhook:
                webhook.mark_as_sending()
                session.commit()
                return True
            return False
        except Exception as e:
            session.rollback()
            raise e
    
    def record_webhook_attempt(
        self,
        delivery_id: uuid.UUID,
        response_status: Optional[int] = None,
        response_body: Optional[str] = None,
        response_headers: Optional[Dict[str, Any]] = None,
        error_message: Optional[str] = None
    ) -> bool:
        """Record a webhook delivery attempt"""
        session = self.get_session()
        try:
            webhook = session.query(WebhookDelivery).filter(WebhookDelivery.id == delivery_id).first()
            if webhook:
                webhook.record_attempt(
                    response_status=response_status,
                    response_body=response_body,
                    response_headers=response_headers,
                    error_message=error_message
                )
                session.commit()
                return True
            return False
        except Exception as e:
            session.rollback()
            raise e
    
    def cancel_webhook(self, delivery_id: uuid.UUID) -> bool:
        """Cancel webhook delivery"""
        session = self.get_session()
        try:
            webhook = session.query(WebhookDelivery).filter(WebhookDelivery.id == delivery_id).first()
            if webhook:
                webhook.cancel()
                session.commit()
                return True
            return False
        except Exception as e:
            session.rollback()
            raise e
    
    def mark_expired_webhooks(self) -> int:
        """Mark expired webhooks and return count"""
        session = self.get_session()
        now = datetime.utcnow()
        
        try:
            expired_webhooks = session.query(WebhookDelivery).filter(
                and_(
                    WebhookDelivery.expires_at <= now,
                    WebhookDelivery.status != WebhookStatusEnum.EXPIRED
                )
            ).all()
            
            count = 0
            for webhook in expired_webhooks:
                webhook.status = WebhookStatusEnum.EXPIRED
                count += 1
            
            session.commit()
            return count
        except Exception as e:
            session.rollback()
            raise e
    
    def cleanup_old_webhooks(self, older_than_days: int = 30) -> int:
        """Clean up old webhook records and return count"""
        session = self.get_session()
        cutoff_date = datetime.utcnow() - timedelta(days=older_than_days)
        
        try:
            # First delete attempts
            old_attempts = session.query(WebhookAttempt).join(WebhookDelivery).filter(
                WebhookDelivery.created_at < cutoff_date
            ).all()
            
            attempt_count = len(old_attempts)
            for attempt in old_attempts:
                session.delete(attempt)
            
            # Then delete webhook deliveries
            old_webhooks = session.query(WebhookDelivery).filter(
                WebhookDelivery.created_at < cutoff_date
            ).all()
            
            webhook_count = len(old_webhooks)
            for webhook in old_webhooks:
                session.delete(webhook)
            
            session.commit()
            return webhook_count
        except Exception as e:
            session.rollback()
            raise e
    
    # Webhook attempt methods
    def create_webhook_attempt(self, webhook_attempt: WebhookAttempt) -> WebhookAttempt:
        """Create a new webhook attempt record"""
        session = self.get_session()
        try:
            session.add(webhook_attempt)
            session.commit()
            session.refresh(webhook_attempt)
            return webhook_attempt
        except Exception as e:
            session.rollback()
            raise e
    
    def get_webhook_attempts(self, delivery_id: uuid.UUID) -> List[WebhookAttempt]:
        """Get all attempts for a webhook delivery"""
        session = self.get_session()
        return session.query(WebhookAttempt).filter(
            WebhookAttempt.webhook_delivery_id == delivery_id
        ).order_by(asc(WebhookAttempt.attempt_number)).all()
    
    def get_webhook_attempts_summary(
        self, 
        delivery_id: uuid.UUID
    ) -> Dict[str, Any]:
        """Get summary of webhook attempts"""
        attempts = self.get_webhook_attempts(delivery_id)
        
        if not attempts:
            return {
                "total_attempts": 0,
                "successful_attempts": 0,
                "failed_attempts": 0,
                "last_attempt": None,
                "average_response_time": None
            }
        
        successful = [a for a in attempts if a.was_successful()]
        failed = [a for a in attempts if not a.was_successful()]
        
        # Calculate average response time
        response_times = [a.response_time_ms for a in attempts if a.response_time_ms is not None]
        avg_response_time = sum(response_times) / len(response_times) if response_times else None
        
        return {
            "total_attempts": len(attempts),
            "successful_attempts": len(successful),
            "failed_attempts": len(failed),
            "last_attempt": attempts[-1].to_dict() if attempts else None,
            "average_response_time": avg_response_time
        }


# Global repository instance
webhook_delivery_repository = WebhookDeliveryRepository()