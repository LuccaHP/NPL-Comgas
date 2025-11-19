"""
Fixtures para testes - Dados de exemplo para validação
Contém dados simulados para transcrições, análises e metadados
"""

import pytest
from uuid import UUID, uuid4
from datetime import datetime
from typing import Dict, Any, List

# === FIXTURES DE DADOS DE ÁUDIO ===

@pytest.fixture
def sample_audio_metadata() -> Dict[str, Any]:
    """Metadados de exemplo para arquivo de áudio"""
    return {
        "filename": "test_call_sample.wav",
        "duration": 180.5,
        "file_size": 2048000,
        "sample_rate": 16000,
        "channels": 1,
        "format": "wav",
        "upload_timestamp": datetime.now().isoformat()
    }

@pytest.fixture
def sample_transcription() -> Dict[str, Any]:
    """Transcrição de exemplo do Watson STT"""
    return {
        "transcript": "Cliente: Olá, preciso de ajuda com minha conta. Atendente: Claro, posso ajudar. Qual o problema específico?",
        "confidence": 0.92,
        "speaker_labels": [
            {"speaker": 0, "from": 0.0, "to": 3.2, "confidence": 0.89},
            {"speaker": 1, "from": 3.2, "to": 8.5, "confidence": 0.94}
        ],
        "words": [
            {"word": "Cliente", "start_time": 0.0, "end_time": 0.8, "confidence": 0.95},
            {"word": "Olá", "start_time": 0.8, "end_time": 1.2, "confidence": 0.92}
        ]
    }

@pytest.fixture
def sample_segments() -> List[Dict[str, Any]]:
    """Segmentos de exemplo separados por locutor"""
    return [
        {
            "speaker": "cliente",
            "text": "Olá, preciso de ajuda com minha conta",
            "start_time": 0.0,
            "end_time": 3.2,
            "confidence": 0.89,
            "word_count": 7
        },
        {
            "speaker": "atendente", 
            "text": "Claro, posso ajudar. Qual o problema específico?",
            "start_time": 3.2,
            "end_time": 8.5,
            "confidence": 0.94,
            "word_count": 8
        }
    ]

# === FIXTURES DE ANÁLISE NLP ===

@pytest.fixture
def sample_qa_criteria() -> List[Dict[str, Any]]:
    """Critérios de QA de exemplo"""
    return [
        {
            "id": "greeting_polite",
            "category": "Saudação",
            "description": "Atendente cumprimentou de forma educada",
            "weight": 0.15,
            "passed": True,
            "score": 1.0
        },
        {
            "id": "problem_identification",
            "category": "Identificação",
            "description": "Problema do cliente foi identificado corretamente",
            "weight": 0.25,
            "passed": True,
            "score": 0.9
        },
        {
            "id": "resolution_offered",
            "category": "Resolução",
            "description": "Solução foi oferecida ao cliente",
            "weight": 0.3,
            "passed": False,
            "score": 0.0
        }
    ]

@pytest.fixture
def sample_nlp_scores() -> Dict[str, float]:
    """Scores de exemplo calculados pelo NLP"""
    return {
        "overall_score": 0.87,
        "greeting_score": 0.95,
        "resolution_score": 0.73,
        "politeness_score": 0.91,
        "efficiency_score": 0.82
    }

# === FIXTURES DE BANCO DE DADOS ===

@pytest.fixture
def sample_call_analysis_data() -> Dict[str, Any]:
    """Dados completos de análise para salvar no banco"""
    call_id = uuid4()
    return {
        "id": call_id,
        "filename": "test_complete_call.wav",
        "duration": 240.0,
        "transcript": "Transcrição completa da chamada de teste com múltiplos segmentos",
        "speaker_count": 2,
        "watson_confidence": 0.93,
        "client_segments": [
            "Olá, preciso de ajuda",
            "Minha conta está bloqueada",
            "Obrigado pela ajuda"
        ],
        "agent_segments": [
            "Bom dia, posso ajudar?",
            "Vou verificar sua conta",
            "Problema resolvido!"
        ],
        "openai_confidence": 0.88,
        "total_criteria": 15,
        "passed_criteria": 12,
        "failed_criteria": 3,
        "overall_score": 0.87,
        "criteria_details": {
            "greeting": {"passed": True, "score": 0.95},
            "resolution": {"passed": False, "score": 0.60}
        },
        "searchable_content": "teste chamada cliente atendente conta problema solução"
    }

# === FIXTURES DE API ===

@pytest.fixture
def api_headers() -> Dict[str, str]:
    """Headers padrão para requisições API"""
    return {
        "Content-Type": "application/json",
        "Accept": "application/json"
    }

@pytest.fixture
def sample_search_query() -> Dict[str, Any]:
    """Query de busca de exemplo"""
    return {
        "query": "problema conta cliente",
        "limit": 5,
        "offset": 0
    }

# === FIXTURES DE MOCK ===

@pytest.fixture
def mock_watson_response() -> Dict[str, Any]:
    """Resposta simulada do Watson STT"""
    return {
        "results": [
            {
                "alternatives": [
                    {
                        "transcript": "Cliente precisa de ajuda com conta",
                        "confidence": 0.92
                    }
                ]
            }
        ],
        "speaker_labels": [
            {
                "from": 0.0,
                "to": 2.5,
                "speaker": 0,
                "confidence": 0.89
            }
        ]
    }

@pytest.fixture
def mock_openai_response() -> Dict[str, Any]:
    """Resposta simulada do OpenAI"""
    return {
        "choices": [
            {
                "message": {
                    "content": '{"overall_score": 0.85, "analysis": "Boa interação"}'
                }
            }
        ],
        "usage": {
            "prompt_tokens": 150,
            "completion_tokens": 50,
            "total_tokens": 200
        }
    }

# === FIXTURES DE CONFIGURAÇÃO ===

@pytest.fixture
def test_database_url() -> str:
    """URL de banco de dados para testes"""
    return "postgresql://test_user:test_pass@localhost:5432/test_nlp_db"

@pytest.fixture
def test_config() -> Dict[str, Any]:
    """Configuração de teste"""
    return {
        "DATABASE_URL": "postgresql://test_user:test_pass@localhost:5432/test_nlp_db",
        "OPENAI_API_KEY": "test_openai_key",
        "WATSON_API_KEY": "test_watson_key",
        "LOG_LEVEL": "DEBUG",
        "TESTING": True
    }