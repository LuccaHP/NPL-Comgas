-- Webhook Delivery System Database Migration
-- Adds tables for webhook delivery tracking with retry logic

-- Create enum types for webhook statuses and event types
CREATE TYPE webhook_status_enum AS ENUM (
    'pending',
    'sending', 
    'delivered',
    'failed',
    'expired',
    'cancelled'
);

CREATE TYPE webhook_event_type_enum AS ENUM (
    'audio_processing_completed',
    'audio_processing_failed',
    'batch_processing_completed',
    'system_notification'
);

-- Main webhook deliveries table
CREATE TABLE webhook_deliveries (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    webhook_id VARCHAR(255) NOT NULL,
    event_type webhook_event_type_enum NOT NULL,
    
    -- Target information
    target_url TEXT NOT NULL,
    http_method VARCHAR(10) NOT NULL DEFAULT 'POST',
    
    -- Content
    payload JSONB NOT NULL,
    headers JSONB,
    
    -- Delivery tracking
    status webhook_status_enum NOT NULL DEFAULT 'pending',
    attempt_count INTEGER NOT NULL DEFAULT 0,
    max_attempts INTEGER NOT NULL DEFAULT 3,
    
    -- Timing
    scheduled_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    next_attempt_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    first_attempt_at TIMESTAMP,
    last_attempt_at TIMESTAMP,
    delivered_at TIMESTAMP,
    expires_at TIMESTAMP,
    
    -- Response tracking
    last_response_status INTEGER,
    last_response_body TEXT,
    last_response_headers JSONB,
    last_error_message TEXT,
    
    -- Retry configuration
    retry_delay_seconds INTEGER NOT NULL DEFAULT 5,
    backoff_multiplier INTEGER NOT NULL DEFAULT 2,
    
    -- Metadata
    source_task_id VARCHAR(255),
    call_analysis_id UUID,
    created_by VARCHAR(255),
    
    -- Timestamps
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- Webhook delivery attempts table for detailed history
CREATE TABLE webhook_attempts (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    webhook_delivery_id UUID NOT NULL REFERENCES webhook_deliveries(id) ON DELETE CASCADE,
    
    -- Attempt details
    attempt_number INTEGER NOT NULL,
    attempted_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    
    -- Request details
    request_url TEXT NOT NULL,
    request_method VARCHAR(10) NOT NULL,
    request_headers JSONB,
    request_body TEXT,
    
    -- Response details
    response_status INTEGER,
    response_headers JSONB,
    response_body TEXT,
    response_time_ms INTEGER,
    
    -- Error details
    error_type VARCHAR(255),
    error_message TEXT,
    
    -- Timing
    duration_ms INTEGER
);

-- Indexes for webhook_deliveries table
CREATE INDEX idx_webhook_deliveries_webhook_id ON webhook_deliveries(webhook_id);
CREATE INDEX idx_webhook_deliveries_event_type ON webhook_deliveries(event_type);
CREATE INDEX idx_webhook_deliveries_status ON webhook_deliveries(status);
CREATE INDEX idx_webhook_deliveries_status_next_attempt ON webhook_deliveries(status, next_attempt_at);
CREATE INDEX idx_webhook_deliveries_event_type_status ON webhook_deliveries(event_type, status);
CREATE INDEX idx_webhook_deliveries_source_task ON webhook_deliveries(source_task_id);
CREATE INDEX idx_webhook_deliveries_call_analysis ON webhook_deliveries(call_analysis_id);
CREATE INDEX idx_webhook_deliveries_expires_at ON webhook_deliveries(expires_at);
CREATE INDEX idx_webhook_deliveries_created_at ON webhook_deliveries(created_at);
CREATE INDEX idx_webhook_deliveries_updated_at ON webhook_deliveries(updated_at);

-- Indexes for webhook_attempts table
CREATE INDEX idx_webhook_attempts_delivery_id ON webhook_attempts(webhook_delivery_id);
CREATE INDEX idx_webhook_attempts_attempted_at ON webhook_attempts(attempted_at);

-- Function to update updated_at timestamp
CREATE OR REPLACE FUNCTION update_webhook_updated_at()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = CURRENT_TIMESTAMP;
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

-- Trigger to automatically update updated_at
CREATE TRIGGER trigger_webhook_deliveries_updated_at
    BEFORE UPDATE ON webhook_deliveries
    FOR EACH ROW
    EXECUTE FUNCTION update_webhook_updated_at();

-- Add foreign key constraint to call_analysis if the table exists
DO $$
BEGIN
    IF EXISTS (SELECT 1 FROM information_schema.tables WHERE table_name = 'call_analysis') THEN
        ALTER TABLE webhook_deliveries 
        ADD CONSTRAINT fk_webhook_call_analysis 
        FOREIGN KEY (call_analysis_id) 
        REFERENCES call_analysis(id) 
        ON DELETE SET NULL;
    END IF;
END $$;

-- Insert sample webhook delivery for testing (optional)
INSERT INTO webhook_deliveries (
    webhook_id,
    event_type,
    target_url,
    payload,
    headers,
    created_by
) VALUES (
    'test-webhook-001',
    'system_notification',
    'https://httpbin.org/post',
    '{"message": "Test webhook delivery", "timestamp": "2025-10-08T10:00:00Z"}',
    '{"X-Test": "true"}',
    'migration_script'
);

-- Grant permissions (adjust as needed for your setup)
-- GRANT SELECT, INSERT, UPDATE, DELETE ON webhook_deliveries TO your_app_user;
-- GRANT SELECT, INSERT, UPDATE, DELETE ON webhook_attempts TO your_app_user;
-- GRANT USAGE ON ALL SEQUENCES IN SCHEMA public TO your_app_user;

COMMIT;