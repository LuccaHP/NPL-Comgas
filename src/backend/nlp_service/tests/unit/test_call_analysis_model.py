"""
Testes unitários para CallAnalysis Model
Valida criação, serialização e métodos do modelo ORM
"""

import pytest
from uuid import uuid4
from datetime import datetime
from unittest.mock import Mock, patch

from api.models.call_analysis import CallAnalysis


class TestCallAnalysisModel:
    """Testes para o modelo CallAnalysis"""
    
    @pytest.fixture
    def sample_call_id(self):
        """UUID de exemplo"""
        return uuid4()
    
    @pytest.fixture
    def sample_analysis_data(self):
        """Dados de análise de exemplo"""
        return {
            "filename": "test_call.wav",
            "duration": 180.5,
            "transcript": "Cliente: Olá, preciso de ajuda. Atendente: Claro, posso ajudar.",
            "speaker_count": 2,
            "watson_confidence": 0.92,
            "client_segments": ["Olá, preciso de ajuda"],
            "agent_segments": ["Claro, posso ajudar"],
            "openai_confidence": 0.88,
            "total_criteria": 15,
            "passed_criteria": 12,
            "failed_criteria": 3,
            "overall_score": 0.85,
            "criteria_details": {
                "greeting": {"passed": True, "score": 0.95},
                "resolution": {"passed": False, "score": 0.60}
            }
        }

    @pytest.mark.unit
    def test_from_analysis_data_creation(self, sample_call_id, sample_analysis_data):
        """Testa criação de CallAnalysis a partir de dados"""
        # Act
        analysis = CallAnalysis.from_analysis_data(sample_call_id, sample_analysis_data)
        
        # Assert
        assert analysis.id is not None  # UUID gerado automaticamente
        assert analysis.filename == "test_call.wav"
        assert analysis.duration == 180.5
        assert analysis.transcript == "Cliente: Olá, preciso de ajuda. Atendente: Claro, posso ajudar."
        assert analysis.speaker_count == 2
        assert analysis.watson_confidence == 0.92
        assert analysis.overall_score == 0.85
        assert analysis.client_segments == ["Olá, preciso de ajuda"]
        assert analysis.agent_segments == ["Claro, posso ajudar"]
        assert analysis.total_criteria == 15
        assert analysis.passed_criteria == 12
        assert analysis.failed_criteria == 3

    @pytest.mark.unit
    def test_from_analysis_data_with_minimal_data(self, sample_call_id):
        """Testa criação com dados mínimos obrigatórios"""
        # Arrange
        minimal_data = {
            "filename": "minimal_test.wav",
            "transcript": "Transcrição básica"
        }
        
        # Act
        analysis = CallAnalysis.from_analysis_data(sample_call_id, minimal_data)
        
        # Assert
        assert analysis.filename == "minimal_test.wav"
        assert analysis.transcript == "Transcrição básica"
        assert analysis.duration is None
        assert analysis.speaker_count is None
        assert analysis.watson_confidence is None
        assert analysis.overall_score is None
        assert analysis.client_segments == []
        assert analysis.agent_segments == []

    @pytest.mark.unit
    def test_searchable_content_generation(self, sample_call_id, sample_analysis_data):
        """Testa geração automática do conteúdo pesquisável"""
        # Act
        analysis = CallAnalysis.from_analysis_data(sample_call_id, sample_analysis_data)
        
        # Assert
        assert analysis.searchable_content is not None
        assert "cliente" in analysis.searchable_content.lower()
        assert "atendente" in analysis.searchable_content.lower()
        assert "ajuda" in analysis.searchable_content.lower()
        # Verifica se combinou transcrição + segmentos
        assert len(analysis.searchable_content) > len(sample_analysis_data["transcript"])

    @pytest.mark.unit
    def test_to_dict_serialization(self, sample_call_id, sample_analysis_data):
        """Testa serialização para dicionário"""
        # Arrange
        analysis = CallAnalysis.from_analysis_data(sample_call_id, sample_analysis_data)
        analysis.created_at = datetime(2025, 9, 25, 15, 30, 0)
        analysis.updated_at = datetime(2025, 9, 25, 15, 31, 0)
        
        # Act
        result_dict = analysis.to_dict()
        
        # Assert
        assert isinstance(result_dict, dict)
        assert result_dict["id"] == str(analysis.id)
        assert result_dict["filename"] == "test_call.wav"
        assert result_dict["duration"] == 180.5
        assert result_dict["transcript"] == sample_analysis_data["transcript"]
        assert result_dict["speaker_count"] == 2
        assert result_dict["watson_confidence"] == 0.92
        assert result_dict["overall_score"] == 0.85
        assert result_dict["created_at"] == "2025-09-25T15:30:00"
        assert result_dict["updated_at"] == "2025-09-25T15:31:00"
        assert isinstance(result_dict["client_segments"], list)
        assert isinstance(result_dict["agent_segments"], list)
        assert isinstance(result_dict["criteria_details"], dict)

    @pytest.mark.unit
    def test_to_dict_with_none_timestamps(self, sample_call_id, sample_analysis_data):
        """Testa serialização com timestamps None"""
        # Arrange
        analysis = CallAnalysis.from_analysis_data(sample_call_id, sample_analysis_data)
        analysis.created_at = None
        analysis.updated_at = None
        
        # Act
        result_dict = analysis.to_dict()
        
        # Assert
        assert result_dict["created_at"] is None
        assert result_dict["updated_at"] is None

    @pytest.mark.unit
    def test_criteria_details_json_handling(self, sample_call_id):
        """Testa manipulação de dados JSON nos critérios"""
        # Arrange
        complex_criteria = {
            "greeting": {
                "passed": True,
                "score": 0.95,
                "details": ["Saudação educada", "Tom apropriado"]
            },
            "resolution": {
                "passed": False,
                "score": 0.40,
                "details": ["Solução não oferecida", "Cliente insatisfeito"],
                "suggestions": ["Oferecer alternativas", "Escalar para supervisor"]
            }
        }
        
        data = {
            "filename": "complex_test.wav",
            "transcript": "Conversa complexa",
            "criteria_details": complex_criteria
        }
        
        # Act
        analysis = CallAnalysis.from_analysis_data(sample_call_id, data)
        result_dict = analysis.to_dict()
        
        # Assert
        assert result_dict["criteria_details"] == complex_criteria
        assert "details" in result_dict["criteria_details"]["greeting"]
        assert "suggestions" in result_dict["criteria_details"]["resolution"]

    @pytest.mark.unit
    def test_array_fields_handling(self, sample_call_id):
        """Testa manipulação dos campos array (client_segments, agent_segments)"""
        # Arrange
        data = {
            "filename": "array_test.wav",
            "transcript": "Teste arrays",
            "client_segments": [
                "Primeira fala do cliente",
                "Segunda fala do cliente",
                "Terceira fala do cliente"
            ],
            "agent_segments": [
                "Primeira resposta do atendente",
                "Segunda resposta do atendente"
            ]
        }
        
        # Act
        analysis = CallAnalysis.from_analysis_data(sample_call_id, data)
        result_dict = analysis.to_dict()
        
        # Assert
        assert len(result_dict["client_segments"]) == 3
        assert len(result_dict["agent_segments"]) == 2
        assert "Primeira fala do cliente" in result_dict["client_segments"]
        assert "Segunda resposta do atendente" in result_dict["agent_segments"]

    @pytest.mark.unit
    def test_model_validation_edge_cases(self, sample_call_id):
        """Testa casos extremos na validação do modelo"""
        # Arrange
        edge_case_data = {
            "filename": "",  # String vazia
            "transcript": None,  # Valor None
            "duration": -1.0,  # Valor negativo
            "speaker_count": 0,  # Zero speakers
            "watson_confidence": 1.5,  # Valor fora do range esperado
            "overall_score": -0.5  # Score negativo
        }
        
        # Act & Assert - Modelo deve lidar com dados inválidos graciosamente
        analysis = CallAnalysis.from_analysis_data(sample_call_id, edge_case_data)
        
        # O modelo deve aceitar os dados mesmo sendo inválidos
        # (validação de negócio deve ser feita em camadas superiores)
        assert analysis.filename == ""
        assert analysis.transcript is None
        assert analysis.duration == -1.0
        assert analysis.speaker_count == 0
        assert analysis.watson_confidence == 1.5
        assert analysis.overall_score == -0.5


class TestCallAnalysisHelperMethods:
    """Testes para métodos auxiliares do CallAnalysis"""
    
    @pytest.mark.unit
    def test_searchable_content_generation_logic(self):
        """Testa lógica específica de geração de conteúdo pesquisável"""
        # Arrange
        call_id = uuid4()
        data = {
            "filename": "search_test.wav",
            "transcript": "Cliente tem problema com conta",
            "client_segments": ["problema com conta", "preciso de solução"],
            "agent_segments": ["vou verificar", "problema resolvido"]
        }
        
        # Act
        analysis = CallAnalysis.from_analysis_data(call_id, data)
        content = analysis.searchable_content
        
        # Assert
        assert "cliente tem problema com conta" in content.lower()
        assert "problema com conta" in content.lower()
        assert "preciso de solução" in content.lower()
        assert "vou verificar" in content.lower()
        assert "problema resolvido" in content.lower()
        
        # Verifica se não há duplicação excessiva
        content_words = content.lower().split()
        assert content_words.count("problema") <= 3  # Aparece no transcript e segmentos