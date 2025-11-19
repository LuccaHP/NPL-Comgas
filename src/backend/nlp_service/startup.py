#!/usr/bin/env python3
"""
Service startup script for NLP service
Handles both API server and consumer modes based on environment variables
"""

import os
import sys
import asyncio
import signal
import logging
from typing import Optional

# Setup logging
logging.basicConfig(
    level=getattr(logging, os.getenv("LOG_LEVEL", "INFO")),
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

def setup_signal_handlers(cleanup_func):
    """Setup graceful shutdown signal handlers"""
    def signal_handler(signum, frame):
        logger.info(f"Received signal {signum}, initiating graceful shutdown...")
        asyncio.create_task(cleanup_func())
        sys.exit(0)
    
    signal.signal(signal.SIGTERM, signal_handler)
    signal.signal(signal.SIGINT, signal_handler)

async def start_api_server():
    """Start FastAPI server"""
    import uvicorn
    logger.info("Starting FastAPI server...")
    
    # Setup signal handlers for graceful shutdown
    async def cleanup():
        logger.info("Cleaning up API server...")
    
    setup_signal_handlers(cleanup)
    
    # Start uvicorn server
    config = uvicorn.Config(
        "main:app",
        host="0.0.0.0",
        port=8000,
        log_level=os.getenv("LOG_LEVEL", "info").lower(),
        reload=False
    )
    server = uvicorn.Server(config)
    await server.serve()

async def start_audio_consumer():
    """Start audio processing consumer"""
    from consumers.audio_processing_consumer import AudioProcessingConsumer
    
    logger.info("Starting audio processing consumer...")
    
    consumer = AudioProcessingConsumer()
    
    # Setup signal handlers for graceful shutdown
    async def cleanup():
        logger.info("Cleaning up audio consumer...")
        await consumer.stop()
    
    setup_signal_handlers(cleanup)
    
    # Start consumer
    await consumer.start()

async def start_webhook_consumer():
    """Start webhook consumer"""
    from consumers.webhook_consumer import WebhookConsumer
    
    logger.info("Starting webhook consumer...")
    
    consumer = WebhookConsumer()
    
    # Setup signal handlers for graceful shutdown
    async def cleanup():
        logger.info("Cleaning up webhook consumer...")
        await consumer.stop()
    
    setup_signal_handlers(cleanup)
    
    # Start consumer
    await consumer.start()

async def main():
    """Main startup function"""
    service_type = os.getenv("SERVICE_TYPE", "api")
    consumer_type = os.getenv("CONSUMER_TYPE", "audio")
    
    logger.info(f"Starting service with type: {service_type}")
    
    try:
        if service_type == "api":
            await start_api_server()
        elif service_type == "consumer":
            if consumer_type == "audio":
                await start_audio_consumer()
            elif consumer_type == "webhook":
                await start_webhook_consumer()
            else:
                raise ValueError(f"Unknown consumer type: {consumer_type}")
        else:
            raise ValueError(f"Unknown service type: {service_type}")
            
    except Exception as e:
        logger.error(f"Failed to start service: {e}")
        sys.exit(1)

if __name__ == "__main__":
    asyncio.run(main())