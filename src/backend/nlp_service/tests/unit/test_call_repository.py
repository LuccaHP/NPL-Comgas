"""
Testes unitários para CallRepository
Valida operações de persistência e consulta de análises de chamadas
"""

import pytest
from unittest.mock import Mock, AsyncMock, patch
from uuid import uuid4
from datetime import datetime
from sqlalchemy.orm import Session

from api.repositories.call_repository import CallRepository
from api.models.call_analysis import CallAnalysis


class TestCallRepository:
    """Testes para operações do CallRepository"""
    
    @pytest.fixture
    def mock_db_session(self):
        """Mock da sessão do banco de dados"""
        mock_session = Mock(spec=Session)
        mock_session.add = Mock()
        mock_session.commit = Mock()
        mock_session.rollback = Mock()
        mock_session.refresh = Mock()
        mock_session.query = Mock()
        return mock_session
    
    @pytest.fixture
    def repository(self, mock_db_session):
        """Instância do CallRepository com mock da sessão"""
        return CallRepository(mock_db_session)
    
    @pytest.fixture
    def sample_call_id(self):
        """UUID de exemplo para testes"""
        return uuid4()
    
    @pytest.fixture
    def sample_metadata(self):
        """Metadados de exemplo para análise"""
        return {
            "filename": "test_call.wav",
            "duration": 120.5,
            "transcript": "Cliente: Olá, preciso de ajuda",
            "speaker_count": 2,
            "watson_confidence": 0.92,
            "overall_score": 0.85
        }

    @pytest.mark.unit
    @pytest.mark.asyncio
    async def test_save_call_analysis_success(self, repository, sample_call_id, sample_metadata, mock_db_session):
        """Testa salvamento bem-sucedido de análise"""
        # Arrange
        mock_analysis = Mock(spec=CallAnalysis)
        mock_analysis.id = sample_call_id
        
        with patch('api.repositories.call_repository.CallAnalysis') as mock_call_analysis_class:
            mock_call_analysis_class.from_analysis_data.return_value = mock_analysis
            
            # Act
            result = await repository.save_call_analysis(
                call_id=sample_call_id,
                metadata=sample_metadata,
                score=0.85,
                full_transcript="Transcrição completa"
            )
            
            # Assert
            assert result["status"] == "success"
            assert result["id"] == str(sample_call_id)
            assert "Call analysis saved to PostgreSQL" in result["message"]
            
            mock_call_analysis_class.from_analysis_data.assert_called_once_with(
                sample_call_id, sample_metadata
            )
            mock_db_session.add.assert_called_once_with(mock_analysis)
            mock_db_session.commit.assert_called_once()
            mock_db_session.refresh.assert_called_once_with(mock_analysis)

    @pytest.mark.unit
    @pytest.mark.asyncio
    async def test_save_call_analysis_failure(self, repository, sample_call_id, sample_metadata, mock_db_session):
        """Testa falha no salvamento de análise"""
        # Arrange
        mock_db_session.add.side_effect = Exception("Database error")
        
        with patch('api.repositories.call_repository.CallAnalysis') as mock_call_analysis_class:
            mock_call_analysis_class.from_analysis_data.return_value = Mock()
            
            # Act & Assert
            with pytest.raises(Exception) as exc_info:
                await repository.save_call_analysis(
                    call_id=sample_call_id,
                    metadata=sample_metadata,
                    score=0.85,
                    full_transcript="Transcrição"
                )
            
            assert "Failed to save call analysis" in str(exc_info.value)
            mock_db_session.rollback.assert_called_once()

    @pytest.mark.unit
    def test_get_call_analysis_found(self, repository, sample_call_id, mock_db_session):
        """Testa busca de análise existente"""
        # Arrange
        mock_analysis = Mock(spec=CallAnalysis)
        mock_analysis.to_dict.return_value = {
            "id": str(sample_call_id),
            "filename": "test.wav",
            "overall_score": 0.85
        }
        
        mock_query = Mock()
        mock_query.filter.return_value.first.return_value = mock_analysis
        mock_db_session.query.return_value = mock_query
        
        # Act
        result = repository.get_call_analysis(sample_call_id)
        
        # Assert
        assert result is not None
        assert result["id"] == str(sample_call_id)
        assert result["filename"] == "test.wav"
        assert result["overall_score"] == 0.85
        
        mock_db_session.query.assert_called_once_with(CallAnalysis)
        mock_query.filter.assert_called_once()

    @pytest.mark.unit
    def test_get_call_analysis_not_found(self, repository, sample_call_id, mock_db_session):
        """Testa busca de análise inexistente"""
        # Arrange
        mock_query = Mock()
        mock_query.filter.return_value.first.return_value = None
        mock_db_session.query.return_value = mock_query
        
        # Act
        result = repository.get_call_analysis(sample_call_id)
        
        # Assert
        assert result is None

    @pytest.mark.unit
    def test_search_calls_by_content_success(self, repository, mock_db_session):
        """Testa busca textual bem-sucedida"""
        # Arrange
        query = "problema cliente"
        limit = 5
        
        mock_row1 = Mock()
        mock_row1.id = uuid4()
        mock_row1.filename = "call1.wav"
        mock_row1.overall_score = 0.85
        mock_row1.greeting_score = 0.9
        mock_row1.resolution_score = 0.8
        mock_row1.full_transcription = "Cliente tem problema"
        mock_row1.created_at = datetime.now()
        
        mock_db_session.execute.return_value = [mock_row1]
        
        # Act
        results = repository.search_calls_by_content(query, limit)
        
        # Assert
        assert len(results) == 1
        assert results[0]["id"] == str(mock_row1.id)
        assert results[0]["filename"] == "call1.wav"
        assert results[0]["overall_score"] == 0.85
        
        mock_db_session.execute.assert_called_once()

    @pytest.mark.unit
    def test_search_calls_by_content_empty(self, repository, mock_db_session):
        """Testa busca textual sem resultados"""
        # Arrange
        mock_db_session.execute.return_value = []
        
        # Act
        results = repository.search_calls_by_content("termo_inexistente", 5)
        
        # Assert
        assert results == []

    @pytest.mark.unit
    def test_get_call_statistics_with_data(self, repository, mock_db_session):
        """Testa cálculo de estatísticas com dados"""
        # Arrange
        mock_query = Mock()
        mock_query.count.return_value = 10
        mock_db_session.query.return_value = mock_query
        
        mock_result = Mock()
        mock_result.avg_overall = 0.85
        mock_result.avg_greeting = 0.90
        mock_result.avg_resolution = 0.80
        mock_db_session.execute.return_value.first.return_value = mock_result
        
        # Act
        stats = repository.get_call_statistics()
        
        # Assert
        assert stats["total_calls"] == 10
        assert stats["average_overall_score"] == 0.85
        assert stats["average_greeting_score"] == 0.90
        assert stats["average_resolution_score"] == 0.80
        assert "calculated_at" in stats

    @pytest.mark.unit
    def test_get_call_statistics_empty_database(self, repository, mock_db_session):
        """Testa estatísticas com banco vazio"""
        # Arrange
        mock_query = Mock()
        mock_query.count.return_value = 0
        mock_db_session.query.return_value = mock_query
        
        # Act
        stats = repository.get_call_statistics()
        
        # Assert
        assert stats["total_calls"] == 0
        assert stats["average_overall_score"] is None
        assert stats["average_greeting_score"] is None
        assert stats["average_resolution_score"] is None
        assert stats["message"] == "No analyses available"

    @pytest.mark.unit
    def test_get_call_statistics_database_error(self, repository, mock_db_session):
        """Testa erro no cálculo de estatísticas"""
        # Arrange
        mock_db_session.query.side_effect = Exception("Database connection failed")
        
        # Act
        stats = repository.get_call_statistics()
        
        # Assert
        assert stats["total_calls"] == 0
        assert "error" in stats
        assert "Database connection failed" in stats["error"]


class TestCallRepositoryIntegration:
    """Testes de integração para CallRepository (requerem banco real)"""
    
    @pytest.mark.integration
    @pytest.mark.database
    def test_full_workflow_with_real_database(self):
        """Teste completo com banco de dados real (deve ser configurado)"""
        # Este teste seria executado apenas com --markers=integration
        # e requer configuração de banco de teste
        pytest.skip("Requires test database configuration")