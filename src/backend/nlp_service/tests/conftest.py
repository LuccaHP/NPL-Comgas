"""
Configurações globais para pytest
Define fixtures compartilhadas e configurações de teste
"""

import pytest
import asyncio
from typing import Generator
from unittest.mock import Mock
from uuid import uuid4

# === CONFIGURAÇÕES GLOBAIS ===

@pytest.fixture(scope="session")
def event_loop():
    """Event loop para testes async"""
    loop = asyncio.new_event_loop()
    yield loop
    loop.close()

@pytest.fixture(autouse=True)
def reset_logging():
    """Reset logging entre testes"""
    import logging
    # Limpar handlers existentes
    logging.getLogger().handlers.clear()
    # Configurar nível de teste
    logging.basicConfig(level=logging.INFO)

# === FIXTURES DE CONFIGURAÇÃO ===

@pytest.fixture
def test_settings():
    """Configurações de teste"""
    return {
        "DATABASE_URL": "postgresql://test:test@localhost:5432/test_nlp",
        "OPENAI_API_KEY": "test_key_openai",
        "WATSON_API_KEY": "test_key_watson",
        "WATSON_URL": "https://test.watson.com",
        "LOG_LEVEL": "DEBUG",
        "TESTING": True,
        "DISABLE_AUTH": True
    }

# === FIXTURES DE MOCK PARA SERVIÇOS EXTERNOS ===

@pytest.fixture
def mock_watson_service():
    """Mock do Watson STT Service"""
    mock_service = Mock()
    mock_service.transcribe_audio.return_value = {
        "transcript": "Transcrição de exemplo do Watson",
        "confidence": 0.92,
        "speaker_labels": [
            {"speaker": 0, "from": 0.0, "to": 5.0, "confidence": 0.89},
            {"speaker": 1, "from": 5.0, "to": 10.0, "confidence": 0.94}
        ],
        "words": [
            {"word": "Transcrição", "start_time": 0.0, "end_time": 1.0, "confidence": 0.95}
        ]
    }
    mock_service.format_transcript.return_value = {
        "id": str(uuid4()),
        "full_text": "Transcrição completa formatada",
        "segments": [
            {"speaker": "cliente", "text": "Primeira parte"},
            {"speaker": "atendente", "text": "Segunda parte"}
        ]
    }
    return mock_service

@pytest.fixture
def mock_openai_service():
    """Mock do OpenAI Service"""
    mock_service = Mock()
    mock_service.calculate_score.return_value = 0.85
    mock_service.analyze_transcript.return_value = {
        "overall_score": 0.85,
        "greeting_score": 0.90,
        "resolution_score": 0.80,
        "criteria_results": [
            {"id": "greeting", "passed": True, "score": 0.90},
            {"id": "resolution", "passed": False, "score": 0.60}
        ]
    }
    return mock_service

@pytest.fixture
def mock_database_session():
    """Mock de sessão do banco de dados"""
    mock_session = Mock()
    
    # Configurar métodos básicos
    mock_session.add = Mock()
    mock_session.commit = Mock()
    mock_session.rollback = Mock()
    mock_session.refresh = Mock()
    mock_session.close = Mock()
    
    # Configurar query builder
    mock_query = Mock()
    mock_query.filter.return_value = mock_query
    mock_query.order_by.return_value = mock_query
    mock_query.limit.return_value = mock_query
    mock_query.offset.return_value = mock_query
    mock_query.all.return_value = []
    mock_query.first.return_value = None
    mock_query.count.return_value = 0
    
    mock_session.query.return_value = mock_query
    mock_session.execute.return_value = Mock(scalar=Mock(return_value=0))
    
    return mock_session

# === FIXTURES DE DADOS DE TESTE ===

@pytest.fixture
def sample_audio_file():
    """Arquivo de áudio simulado"""
    return {
        "filename": "test_audio.wav",
        "content": b"fake_audio_content_for_testing",
        "size": 1024,
        "content_type": "audio/wav"
    }

@pytest.fixture
def sample_transcription_result():
    """Resultado de transcrição de exemplo"""
    return {
        "transcript": "Cliente: Olá, preciso de ajuda com minha conta. Atendente: Claro, posso verificar para você.",
        "confidence": 0.92,
        "duration": 15.5,
        "speaker_count": 2,
        "segments": [
            {
                "speaker": "cliente",
                "text": "Olá, preciso de ajuda com minha conta",
                "start_time": 0.0,
                "end_time": 3.5,
                "confidence": 0.89
            },
            {
                "speaker": "atendente", 
                "text": "Claro, posso verificar para você",
                "start_time": 3.5,
                "end_time": 6.8,
                "confidence": 0.95
            }
        ]
    }

@pytest.fixture
def sample_analysis_result():
    """Resultado de análise NLP de exemplo"""
    return {
        "overall_score": 0.87,
        "greeting_score": 0.95,
        "resolution_score": 0.75,
        "efficiency_score": 0.82,
        "politeness_score": 0.93,
        "criteria_details": {
            "greeting_polite": {"passed": True, "score": 0.95},
            "problem_identified": {"passed": True, "score": 0.90},
            "solution_offered": {"passed": False, "score": 0.60},
            "call_concluded": {"passed": True, "score": 0.85}
        },
        "total_criteria": 15,
        "passed_criteria": 12,
        "failed_criteria": 3
    }

# === FIXTURES DE UTILITÁRIOS ===

@pytest.fixture
def generate_uuid():
    """Gerador de UUIDs para testes"""
    def _generate():
        return uuid4()
    return _generate

@pytest.fixture
def create_test_call_analysis():
    """Factory para criar análises de teste"""
    def _create(call_id=None, **kwargs):
        if call_id is None:
            call_id = uuid4()
        
        default_data = {
            "id": call_id,
            "filename": "test_call.wav",
            "duration": 120.0,
            "transcript": "Transcrição de teste",
            "speaker_count": 2,
            "watson_confidence": 0.92,
            "overall_score": 0.85,
            "client_segments": ["Segmento cliente"],
            "agent_segments": ["Segmento atendente"],
            "criteria_details": {"test": {"passed": True, "score": 0.9}}
        }
        
        # Sobrescrever com kwargs fornecidos
        default_data.update(kwargs)
        return default_data
    
    return _create

# === MARKERS PERSONALIZADOS ===

def pytest_configure(config):
    """Configuração personalizada do pytest"""
    config.addinivalue_line(
        "markers", 
        "unit: marca testes unitários (rápidos, isolados)"
    )
    config.addinivalue_line(
        "markers", 
        "integration: marca testes de integração (lentos, requerem serviços)"
    )
    config.addinivalue_line(
        "markers", 
        "database: marca testes que requerem banco de dados"
    )
    config.addinivalue_line(
        "markers", 
        "nlp: marca testes de funcionalidade NLP"
    )
    config.addinivalue_line(
        "markers", 
        "api: marca testes de endpoints API"
    )
    config.addinivalue_line(
        "markers", 
        "performance: marca testes de performance"
    )
    config.addinivalue_line(
        "markers", 
        "realistic: marca testes com dados realistas"
    )

# === HOOKS DE TESTE ===

@pytest.fixture(autouse=True)
def cleanup_after_test():
    """Limpeza automática após cada teste"""
    yield
    # Cleanup que roda após cada teste
    # Ex: limpar arquivos temporários, resetar mocks, etc.
    pass

def pytest_runtest_setup(item):
    """Setup executado antes de cada teste"""
    # Aqui poderiam ser feitas configurações específicas
    # baseadas nos markers do teste
    if "database" in item.keywords and not item.config.getoption("--database"):
        pytest.skip("Teste de banco requer --database flag")

def pytest_addoption(parser):
    """Adiciona opções customizadas ao pytest"""
    parser.addoption(
        "--database", 
        action="store_true", 
        default=False, 
        help="Executa testes que requerem banco de dados"
    )
    parser.addoption(
        "--integration", 
        action="store_true", 
        default=False, 
        help="Executa testes de integração"
    )
    parser.addoption(
        "--performance", 
        action="store_true", 
        default=False, 
        help="Executa testes de performance"
    )