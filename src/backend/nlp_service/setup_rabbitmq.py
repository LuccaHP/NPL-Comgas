#!/usr/bin/env python3
"""
Script para configurar topologia RabbitMQ
Execute este script para configurar exchanges, queues e bindings
"""

import sys
import os
import logging

# Add current directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from api.messaging import ensure_topology_setup, rabbitmq_client

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)


def main():
    """Setup RabbitMQ topology"""
    try:
        logger.info("🚀 Starting RabbitMQ topology setup...")
        
        # Setup topology
        success = ensure_topology_setup()
        
        if success:
            logger.info("✅ RabbitMQ topology setup completed successfully!")
            
            # Show queue information
            logger.info("📊 Queue information:")
            queues = ['audio.processing', 'audio.completed', 'audio.failed', 'dead.letter.queue']
            
            for queue_name in queues:
                info = rabbitmq_client.get_queue_info(queue_name)
                if info:
                    logger.info(f"  - {queue_name}: {info['message_count']} messages, {info['consumer_count']} consumers")
                else:
                    logger.warning(f"  - {queue_name}: Failed to get info")
            
            # Test health check
            health = rabbitmq_client.health_check()
            logger.info(f"🏥 Health check: {health['status']}")
            
            return 0
        else:
            logger.error("❌ RabbitMQ topology setup failed!")
            return 1
            
    except Exception as e:
        logger.error(f"❌ Unexpected error: {e}")
        return 1
    
    finally:
        # Clean disconnect
        rabbitmq_client.disconnect()


if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)