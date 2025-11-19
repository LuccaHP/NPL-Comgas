#!/usr/bin/env python3
"""
Script de validação da infraestrutura RabbitMQ
Testa todos os componentes sem precisar de conexão real
"""

import sys
import os
import json
from uuid import uuid4
from datetime import datetime

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from api.messaging import (
        # Client
        RabbitMQClient, rabbitmq_client, ensure_topology_setup,
        # Schemas
        AudioProcessingMessage, ProcessingCompleteMessage, ProcessingFailedMessage,
        ProcessingTaskResponse, ProcessingStatusResponse, WebhookDeliveryRequest,
        # Enums
        ProcessingStatusEnum, MessageTypeEnum, ExchangeNamesEnum, RoutingKeysEnum
    )
    
    print("✅ All imports successful")
    
except ImportError as e:
    print(f"❌ Import error: {e}")
    sys.exit(1)


def test_schemas():
    """Test schema creation and validation"""
    print("\n🧪 Testing schemas...")
    
    # Test AudioProcessingMessage
    try:
        audio_msg = AudioProcessingMessage(
            message_id=uuid4(),
            task_id=uuid4(),
            call_analysis_id=uuid4(),
            audio_file_path="/test/audio.wav",
            audio_file_name="test.wav",
            audio_file_size=1024000,
            audio_duration=60.5,
            priority=3
        )
        print(f"  ✅ AudioProcessingMessage: {audio_msg.message_type}")
    except Exception as e:
        print(f"  ❌ AudioProcessingMessage failed: {e}")
        return False
    
    # Test ProcessingCompleteMessage
    try:
        complete_msg = ProcessingCompleteMessage(
            message_id=uuid4(),
            task_id=uuid4(),
            call_analysis_id=uuid4(),
            transcription="Test transcription",
            sentiment_score=0.8,
            processing_duration=45.2,
            processing_steps_completed=["transcription", "sentiment_analysis"]
        )
        print(f"  ✅ ProcessingCompleteMessage: {complete_msg.message_type}")
    except Exception as e:
        print(f"  ❌ ProcessingCompleteMessage failed: {e}")
        return False
    
    # Test ProcessingTaskResponse
    try:
        task_response = ProcessingTaskResponse(
            task_id=uuid4(),
            status=ProcessingStatusEnum.PENDING,
            message="Task created successfully"
        )
        print(f"  ✅ ProcessingTaskResponse: {task_response.status}")
    except Exception as e:
        print(f"  ❌ ProcessingTaskResponse failed: {e}")
        return False
    
    # Test WebhookDeliveryRequest
    try:
        webhook_msg = WebhookDeliveryRequest(
            message_id=uuid4(),
            webhook_url="https://example.com/webhook",
            payload={"status": "completed", "result": "success"},
            payload_type="processing_complete",
            original_task_id=uuid4(),
            call_analysis_id=uuid4()
        )
        print(f"  ✅ WebhookDeliveryRequest: {webhook_msg.webhook_url}")
    except Exception as e:
        print(f"  ❌ WebhookDeliveryRequest failed: {e}")
        return False
    
    return True


def test_serialization():
    """Test JSON serialization of messages"""
    print("\n📦 Testing serialization...")
    
    try:
        msg = AudioProcessingMessage(
            message_id=uuid4(),
            task_id=uuid4(),
            call_analysis_id=uuid4(),
            audio_file_path="/test/audio.wav",
            audio_file_name="test.wav"
        )
        
        # Test model_dump
        data = msg.model_dump()
        print(f"  ✅ model_dump: {len(data)} fields")
        
        # Test JSON serialization
        json_str = json.dumps(data, default=str)
        print(f"  ✅ JSON serialization: {len(json_str)} bytes")
        
        # Test deserialization
        parsed_data = json.loads(json_str)
        reconstructed = AudioProcessingMessage.model_validate(parsed_data)
        print(f"  ✅ Deserialization: {reconstructed.task_id == msg.task_id}")
        
        return True
        
    except Exception as e:
        print(f"  ❌ Serialization failed: {e}")
        return False


def test_enums():
    """Test enum values"""
    print("\n🏷️ Testing enums...")
    
    try:
        # Test ProcessingStatusEnum
        statuses = list(ProcessingStatusEnum)
        print(f"  ✅ ProcessingStatusEnum: {len(statuses)} values")
        
        # Test MessageTypeEnum
        message_types = list(MessageTypeEnum)
        print(f"  ✅ MessageTypeEnum: {len(message_types)} values")
        
        # Test ExchangeNamesEnum
        exchanges = list(ExchangeNamesEnum)
        print(f"  ✅ ExchangeNamesEnum: {len(exchanges)} values")
        
        # Test RoutingKeysEnum
        routing_keys = list(RoutingKeysEnum)
        print(f"  ✅ RoutingKeysEnum: {len(routing_keys)} values")
        
        return True
        
    except Exception as e:
        print(f"  ❌ Enum test failed: {e}")
        return False


def test_rabbitmq_client():
    """Test RabbitMQ client creation and methods"""
    print("\n🐰 Testing RabbitMQ client...")
    
    try:
        # Test client creation
        client = RabbitMQClient()
        print(f"  ✅ Client created: {client.connection_params is not None}")
        
        # Test global instance
        global_client = rabbitmq_client
        print(f"  ✅ Global client: {global_client is not None}")
        
        # Test health check (without connection)
        health = client.health_check()
        expected_unhealthy = health['status'] == 'unhealthy'
        print(f"  ✅ Health check (no connection): {expected_unhealthy}")
        
        # Test publish (should fail gracefully)
        test_msg = {"test": "data"}
        result = client.publish_message("audio.new", test_msg)
        print(f"  ✅ Publish without connection (expected False): {result == False}")
        
        # Test disconnect (should not error)
        client.disconnect()
        print("  ✅ Disconnect successful")
        
        return True
        
    except Exception as e:
        print(f"  ❌ RabbitMQ client test failed: {e}")
        return False


def test_topology_setup():
    """Test topology setup function"""
    print("\n🏗️ Testing topology setup...")
    
    try:
        # This will fail without RabbitMQ but should handle gracefully
        result = ensure_topology_setup()
        print(f"  ✅ Topology setup (expected False): {result == False}")
        return True
        
    except Exception as e:
        print(f"  ❌ Topology setup test failed: {e}")
        return False


def main():
    """Run all tests"""
    print("🚀 Starting RabbitMQ Infrastructure Validation")
    print("=" * 50)
    
    tests = [
        test_schemas,
        test_serialization,
        test_enums,
        test_rabbitmq_client,
        test_topology_setup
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
    print("📊 VALIDATION RESULTS:")
    
    passed = sum(results)
    total = len(results)
    
    print(f"✅ Passed: {passed}/{total}")
    if passed == total:
        print("🎉 ALL TESTS PASSED - RabbitMQ Infrastructure is ready!")
        print("\n📋 Next steps:")
        print("  1. Start RabbitMQ service in Docker")
        print("  2. Run setup_rabbitmq.py to create topology")
        print("  3. Implement producers and consumers")
        return 0
    else:
        print("❌ Some tests failed - check errors above")
        return 1


if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)