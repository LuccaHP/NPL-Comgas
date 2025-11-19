"""
Webhook Management API Controller
REST API endpoints for managing webhook deliveries
"""

import uuid
from datetime import datetime
from typing import Dict, Any, Optional, List
from fastapi import APIRouter, HTTPException, Query, Path, Body
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field

from api.models.webhook_delivery import WebhookEventTypeEnum, WebhookStatusEnum
from api.services.webhook_service import webhook_delivery_service

# Create router
router = APIRouter(prefix="/webhooks", tags=["webhooks"])


class CreateWebhookRequest(BaseModel):
    """Request model for creating webhooks"""
    webhook_id: str = Field(..., description="Unique webhook identifier")
    event_type: WebhookEventTypeEnum = Field(..., description="Event type")
    target_url: str = Field(..., description="Target URL for webhook delivery")
    payload: Dict[str, Any] = Field(..., description="Webhook payload")
    source_task_id: Optional[str] = Field(None, description="Source task ID")
    call_analysis_id: Optional[str] = Field(None, description="Call analysis ID")
    headers: Optional[Dict[str, str]] = Field(None, description="Custom headers")
    max_attempts: int = Field(3, ge=1, le=10, description="Maximum delivery attempts")
    retry_delay_seconds: int = Field(5, ge=1, le=3600, description="Initial retry delay")
    expires_in_hours: Optional[int] = Field(24, ge=1, le=168, description="Expiration hours")
    http_method: str = Field("POST", description="HTTP method")


class WebhookResponse(BaseModel):
    """Response model for webhook operations"""
    success: bool
    message: str
    data: Optional[Dict[str, Any]] = None


@router.post("/create", response_model=WebhookResponse)
async def create_webhook(request: CreateWebhookRequest) -> WebhookResponse:
    """
    Create a new webhook for delivery
    
    Creates a webhook delivery record and schedules it for delivery.
    """
    try:
        # Parse call_analysis_id if provided
        call_analysis_id = None
        if request.call_analysis_id:
            try:
                call_analysis_id = uuid.UUID(request.call_analysis_id)
            except ValueError:
                raise HTTPException(status_code=400, detail="Invalid call_analysis_id format")
        
        # Create webhook
        webhook_delivery = webhook_delivery_service.create_webhook(
            webhook_id=request.webhook_id,
            event_type=request.event_type,
            target_url=request.target_url,
            payload=request.payload,
            source_task_id=request.source_task_id,
            call_analysis_id=call_analysis_id,
            headers=request.headers,
            max_attempts=request.max_attempts,
            retry_delay_seconds=request.retry_delay_seconds,
            expires_in_hours=request.expires_in_hours,
            http_method=request.http_method.upper()
        )
        
        # Schedule for delivery
        async with webhook_delivery_service:
            scheduled = await webhook_delivery_service.schedule_webhook_delivery(webhook_delivery)
        
        if not scheduled:
            raise HTTPException(status_code=500, detail="Failed to schedule webhook for delivery")
        
        return WebhookResponse(
            success=True,
            message=f"Webhook {request.webhook_id} created and scheduled for delivery",
            data=webhook_delivery.to_dict()
        )
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to create webhook: {str(e)}")


@router.get("/status/{webhook_id}", response_model=WebhookResponse)
async def get_webhook_status(
    webhook_id: str = Path(..., description="Webhook identifier")
) -> WebhookResponse:
    """
    Get webhook delivery status
    
    Returns detailed information about webhook delivery status,
    including delivery attempts and current state.
    """
    try:
        status_data = webhook_delivery_service.get_webhook_status(webhook_id)
        
        if not status_data:
            raise HTTPException(status_code=404, detail=f"Webhook {webhook_id} not found")
        
        return WebhookResponse(
            success=True,
            message=f"Retrieved status for webhook {webhook_id}",
            data=status_data
        )
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to get webhook status: {str(e)}")


@router.post("/cancel/{webhook_id}", response_model=WebhookResponse)
async def cancel_webhook(
    webhook_id: str = Path(..., description="Webhook identifier")
) -> WebhookResponse:
    """
    Cancel webhook delivery
    
    Cancels a pending webhook delivery. Already delivered webhooks cannot be cancelled.
    """
    try:
        success = webhook_delivery_service.cancel_webhook(webhook_id)
        
        if not success:
            raise HTTPException(status_code=404, detail=f"Webhook {webhook_id} not found or cannot be cancelled")
        
        return WebhookResponse(
            success=True,
            message=f"Webhook {webhook_id} cancelled successfully"
        )
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to cancel webhook: {str(e)}")


@router.get("/statistics", response_model=WebhookResponse)
async def get_webhook_statistics(
    since_hours: int = Query(24, ge=1, le=720, description="Hours back to include"),
    event_type: Optional[WebhookEventTypeEnum] = Query(None, description="Filter by event type")
) -> WebhookResponse:
    """
    Get webhook delivery statistics
    
    Returns statistics about webhook deliveries including success rates,
    failure counts, and performance metrics.
    """
    try:
        stats = webhook_delivery_service.get_webhook_statistics(
            since_hours=since_hours,
            event_type=event_type
        )
        
        return WebhookResponse(
            success=True,
            message=f"Retrieved webhook statistics for last {since_hours} hours",
            data=stats
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to get statistics: {str(e)}")


@router.get("/list", response_model=WebhookResponse)
async def list_webhooks(
    task_id: Optional[str] = Query(None, description="Filter by task ID"),
    call_analysis_id: Optional[str] = Query(None, description="Filter by call analysis ID"),
    status: Optional[WebhookStatusEnum] = Query(None, description="Filter by status"),
    event_type: Optional[WebhookEventTypeEnum] = Query(None, description="Filter by event type"),
    limit: int = Query(50, ge=1, le=200, description="Maximum number of results")
) -> WebhookResponse:
    """
    List webhooks with optional filtering
    
    Returns a list of webhooks matching the specified criteria.
    """
    try:
        from api.repositories.webhook_repository import webhook_delivery_repository
        
        # Get session and build query
        session = webhook_delivery_repository.get_session()
        query = session.query(webhook_delivery_repository.WebhookDelivery)
        
        # Apply filters
        if task_id:
            query = query.filter(webhook_delivery_repository.WebhookDelivery.source_task_id == task_id)
        
        if call_analysis_id:
            try:
                call_id_uuid = uuid.UUID(call_analysis_id)
                query = query.filter(webhook_delivery_repository.WebhookDelivery.call_analysis_id == call_id_uuid)
            except ValueError:
                raise HTTPException(status_code=400, detail="Invalid call_analysis_id format")
        
        if status:
            query = query.filter(webhook_delivery_repository.WebhookDelivery.status == status)
        
        if event_type:
            query = query.filter(webhook_delivery_repository.WebhookDelivery.event_type == event_type)
        
        # Order by created_at desc and limit
        webhooks = query.order_by(
            webhook_delivery_repository.WebhookDelivery.created_at.desc()
        ).limit(limit).all()
        
        # Convert to dict
        webhook_list = [webhook.to_dict() for webhook in webhooks]
        
        return WebhookResponse(
            success=True,
            message=f"Retrieved {len(webhook_list)} webhooks",
            data={
                "webhooks": webhook_list,
                "count": len(webhook_list),
                "filters": {
                    "task_id": task_id,
                    "call_analysis_id": call_analysis_id,
                    "status": status.value if status else None,
                    "event_type": event_type.value if event_type else None
                }
            }
        )
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to list webhooks: {str(e)}")


@router.post("/retry/{webhook_id}", response_model=WebhookResponse)
async def retry_webhook(
    webhook_id: str = Path(..., description="Webhook identifier")
) -> WebhookResponse:
    """
    Manually retry webhook delivery
    
    Forces a retry attempt for a failed webhook, even if it hasn't reached
    the scheduled retry time yet.
    """
    try:
        from api.repositories.webhook_repository import webhook_delivery_repository
        
        # Get webhook
        webhook_delivery = webhook_delivery_repository.get_webhook_delivery_by_webhook_id(webhook_id)
        if not webhook_delivery:
            raise HTTPException(status_code=404, detail=f"Webhook {webhook_id} not found")
        
        # Check if retry is allowed
        if webhook_delivery.should_give_up():
            raise HTTPException(
                status_code=400, 
                detail=f"Webhook {webhook_id} cannot be retried (max attempts reached or expired)"
            )
        
        # Reset status to pending and schedule immediately
        webhook_delivery.status = WebhookStatusEnum.PENDING
        webhook_delivery.next_attempt_at = datetime.utcnow()
        webhook_delivery_repository.update_webhook_delivery(webhook_delivery)
        
        # Schedule for delivery
        async with webhook_delivery_service:
            scheduled = await webhook_delivery_service.schedule_webhook_delivery(webhook_delivery)
        
        if not scheduled:
            raise HTTPException(status_code=500, detail="Failed to schedule webhook retry")
        
        return WebhookResponse(
            success=True,
            message=f"Webhook {webhook_id} scheduled for retry"
        )
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to retry webhook: {str(e)}")


@router.post("/cleanup", response_model=WebhookResponse)
async def cleanup_webhooks(
    mark_expired: bool = Body(True, description="Mark expired webhooks"),
    delete_old_days: Optional[int] = Body(None, ge=1, le=365, description="Delete webhooks older than N days")
) -> WebhookResponse:
    """
    Cleanup webhook records
    
    Marks expired webhooks and optionally deletes old webhook records
    to free up database space.
    """
    try:
        cleanup_results = {}
        
        if mark_expired:
            expired_count = webhook_delivery_service.cleanup_expired_webhooks()
            cleanup_results["expired_marked"] = expired_count
        
        if delete_old_days:
            deleted_count = webhook_delivery_service.cleanup_old_webhooks(delete_old_days)
            cleanup_results["old_deleted"] = deleted_count
        
        return WebhookResponse(
            success=True,
            message="Webhook cleanup completed",
            data=cleanup_results
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to cleanup webhooks: {str(e)}")


@router.post("/process-pending", response_model=WebhookResponse)
async def process_pending_webhooks(
    batch_size: int = Body(10, ge=1, le=100, description="Number of webhooks to process")
) -> WebhookResponse:
    """
    Process pending webhooks
    
    Manually trigger processing of pending webhooks that are ready for delivery.
    This is useful for troubleshooting or manual intervention.
    """
    try:
        async with webhook_delivery_service:
            processed_count = await webhook_delivery_service.process_pending_webhooks(batch_size)
        
        return WebhookResponse(
            success=True,
            message=f"Processed {processed_count} pending webhooks",
            data={"processed_count": processed_count}
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to process pending webhooks: {str(e)}")


@router.get("/health", response_model=WebhookResponse)
async def webhook_system_health() -> WebhookResponse:
    """
    Get webhook system health status
    
    Returns health information about the webhook delivery system.
    """
    try:
        # Get recent statistics
        stats = webhook_delivery_service.get_webhook_statistics(since_hours=1)
        
        # Check for pending webhooks
        from api.repositories.webhook_repository import webhook_delivery_repository
        pending_count = len(webhook_delivery_repository.get_pending_webhooks(limit=1000))
        
        health_data = {
            "status": "healthy",
            "timestamp": datetime.utcnow().isoformat(),
            "recent_statistics": stats,
            "pending_webhooks": pending_count,
            "system_info": {
                "webhook_delivery_service": "active",
                "repository": "connected"
            }
        }
        
        # Determine overall health
        if stats.get("success_rate", 0) < 0.8 and stats.get("total", 0) > 0:
            health_data["status"] = "degraded"
        
        if pending_count > 100:
            health_data["status"] = "degraded"
            health_data["warnings"] = [f"High number of pending webhooks: {pending_count}"]
        
        return WebhookResponse(
            success=True,
            message="Webhook system health check completed",
            data=health_data
        )
        
    except Exception as e:
        return WebhookResponse(
            success=False,
            message=f"Health check failed: {str(e)}",
            data={"status": "unhealthy", "error": str(e)}
        )