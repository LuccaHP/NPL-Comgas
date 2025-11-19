-- Migration: Add messaging/async processing fields to call_analysis
-- Purpose: Enable async task tracking with RabbitMQ message queue
-- Created: 2025-10-07
-- Author: System Migration

-- Add processing status tracking
ALTER TABLE call_analysis 
ADD COLUMN IF NOT EXISTS processing_status VARCHAR(20) DEFAULT 'pending' CHECK (processing_status IN ('pending', 'processing', 'completed', 'failed'));

-- Add task correlation ID (links HTTP request -> RabbitMQ message -> DB record)
ALTER TABLE call_analysis 
ADD COLUMN IF NOT EXISTS task_id UUID UNIQUE;

-- Add retry mechanism fields
ALTER TABLE call_analysis 
ADD COLUMN IF NOT EXISTS retry_count INTEGER DEFAULT 0 CHECK (retry_count >= 0);

-- Add error tracking
ALTER TABLE call_analysis 
ADD COLUMN IF NOT EXISTS error_message TEXT;

-- Add processing timestamps for metrics/SLA
ALTER TABLE call_analysis 
ADD COLUMN IF NOT EXISTS started_at TIMESTAMP;

ALTER TABLE call_analysis 
ADD COLUMN IF NOT EXISTS completed_at TIMESTAMP;

-- Create indexes for common queries
CREATE INDEX IF NOT EXISTS idx_call_analysis_task_id 
    ON call_analysis(task_id);

CREATE INDEX IF NOT EXISTS idx_call_analysis_status 
    ON call_analysis(processing_status);

CREATE INDEX IF NOT EXISTS idx_call_analysis_status_created 
    ON call_analysis(processing_status, created_at DESC);

-- Add comments for documentation
COMMENT ON COLUMN call_analysis.processing_status IS 'Current status of async processing: pending, processing, completed, failed';
COMMENT ON COLUMN call_analysis.task_id IS 'UUID correlation ID linking HTTP request to RabbitMQ message';
COMMENT ON COLUMN call_analysis.retry_count IS 'Number of processing retry attempts (for failed tasks)';
COMMENT ON COLUMN call_analysis.error_message IS 'Error description if processing failed';
COMMENT ON COLUMN call_analysis.started_at IS 'Timestamp when worker started processing';
COMMENT ON COLUMN call_analysis.completed_at IS 'Timestamp when processing finished (success or failure)';
