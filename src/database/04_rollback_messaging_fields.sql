-- Rollback script for 04_add_messaging_fields.sql
-- Use this script to revert the migration if needed
-- Created: 2025-10-07

-- Drop indexes first
DROP INDEX IF EXISTS idx_call_analysis_task_id;
DROP INDEX IF EXISTS idx_call_analysis_status;
DROP INDEX IF EXISTS idx_call_analysis_status_created;

-- Drop columns added by migration
ALTER TABLE call_analysis DROP COLUMN IF EXISTS processing_status;
ALTER TABLE call_analysis DROP COLUMN IF EXISTS task_id;
ALTER TABLE call_analysis DROP COLUMN IF EXISTS retry_count;
ALTER TABLE call_analysis DROP COLUMN IF EXISTS error_message;
ALTER TABLE call_analysis DROP COLUMN IF EXISTS started_at;
ALTER TABLE call_analysis DROP COLUMN IF EXISTS completed_at;

-- Note: Column comments are automatically removed when columns are dropped
