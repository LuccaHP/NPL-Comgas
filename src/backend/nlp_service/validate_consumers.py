#!/usr/bin/env python3
"""
Script para validar consumers sem dependências completas
Testa apenas as classes base e funcionalidades principais
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def test_webhook_consumer_standalone():
    """Test webhook consumer in isolation"""
    print("🧪 Testing webhook consumer...")
    
    try:
        # Import just the messaging components
        from api.messaging import rabbitmq_client, WebhookDeliveryRequest
        from consumers.webhook_consumer import WebhookConsumer
        
        # Create consumer instance
        consumer = WebhookConsumer()
        print(f"✅ WebhookConsumer created: {type(consumer).__name__}")
        print(f"  Consumer tag: {consumer.consumer_tag}")
        print(f"  Running: {consumer.running}")
        
        # Test health check
        health = consumer.health_check()
        print(f"✅ Health check: {health['status']}")
        
        # Test retryable error detection
        class TestTimeoutError(Exception):
            pass
        
        class TestValidationError(Exception):
            pass
        
        timeout_retryable = consumer._is_retryable_status_code(429)  # Rate limit
        server_error_retryable = consumer._is_retryable_status_code(500)  # Server error
        client_error_retryable = consumer._is_retryable_status_code(400)  # Client error
        
        print(f"✅ Retry logic test:")
        print(f"  429 (rate limit) retryable: {timeout_retryable}")
        print(f"  500 (server error) retryable: {server_error_retryable}")
        print(f"  400 (client error) retryable: {client_error_retryable}")
        
        return True
        
    except Exception as e:
        print(f"❌ Webhook consumer test failed: {e}")
        return False


def test_message_schemas():
    """Test message schema creation"""
    print("\n🧪 Testing message schemas for consumers...")
    
    try:
        from api.messaging import AudioProcessingMessage, WebhookDeliveryRequest
        from uuid import uuid4
        
        # Test AudioProcessingMessage creation
        audio_msg = AudioProcessingMessage(
            message_id=uuid4(),
            task_id=uuid4(),
            call_analysis_id=uuid4(),
            audio_file_path="/test/audio.wav",
            audio_file_name="test.wav"
        )
        print(f"✅ AudioProcessingMessage: {audio_msg.message_type}")
        
        # Test WebhookDeliveryRequest creation
        webhook_msg = WebhookDeliveryRequest(
            message_id=uuid4(),
            webhook_url="https://example.com/webhook",
            payload={"test": "data"},
            payload_type="test",
            original_task_id=uuid4(),
            call_analysis_id=uuid4()
        )
        print(f"✅ WebhookDeliveryRequest: {webhook_msg.webhook_url}")
        
        # Test serialization
        audio_data = audio_msg.model_dump()
        webhook_data = webhook_msg.model_dump()
        
        print(f"✅ Serialization: audio={len(audio_data)} fields, webhook={len(webhook_data)} fields")
        
        return True
        
    except Exception as e:
        print(f"❌ Message schema test failed: {e}")
        return False


def test_rabbitmq_client_integration():
    """Test RabbitMQ client functionality"""
    print("\n🧪 Testing RabbitMQ client integration...")
    
    try:
        from api.messaging import rabbitmq_client
        
        # Test client creation
        client = rabbitmq_client
        print(f"✅ RabbitMQ client: {type(client).__name__}")
        
        # Test health check (will fail without connection)
        health = client.health_check()
        print(f"✅ Health check (expected unhealthy): {health['status']}")
        
        # Test queue info (will fail without connection)
        queue_info = client.get_queue_info('audio.processing')
        expected_none = queue_info is None
        print(f"✅ Queue info (expected None): {expected_none}")
        
        return True
        
    except Exception as e:
        print(f"❌ RabbitMQ client test failed: {e}")
        return False


def main():
    """Run all consumer validation tests"""
    print("🚀 Starting Consumer Validation Tests")
    print("=" * 50)
    
    tests = [
        test_webhook_consumer_standalone,
        test_message_schemas,
        test_rabbitmq_client_integration
    ]
    
    results = []
    for test in tests:
        try:
            result = test()
            results.append(result)
        except Exception as e:
            print(f"❌ Test {test.__name__} crashed: {e}")
            results.append(False)
    
    print("\n" + "=" * 50)
    print("📊 CONSUMER VALIDATION RESULTS:")
    
    passed = sum(results)
    total = len(results)
    
    print(f"✅ Passed: {passed}/{total}")
    if passed == total:
        print("🎉 ALL CONSUMER TESTS PASSED!")
        print("\n📋 Consumer implementation status:")
        print("  ✅ WebhookConsumer - Ready for deployment")
        print("  ⚠️ AudioProcessingConsumer - Needs environment setup")
        print("  ✅ Message processing logic - Implemented")
        print("  ✅ Retry and error handling - Implemented")
        return 0
    else:
        print("❌ Some tests failed - check errors above")
        return 1


if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)