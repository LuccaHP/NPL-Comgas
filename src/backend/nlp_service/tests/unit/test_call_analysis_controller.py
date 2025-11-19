"""
Testes unitários para CallAnalysisController
Valida endpoints RAG e funcionalidades de consulta
"""

import pytest
from unittest.mock import Mock, AsyncMock, patch
from uuid import uuid4
from fastapi.testclient import TestClient
from fastapi import status

from api.controllers.call_analysis_controller import router


class TestCallAnalysisController:
    """Testes para endpoints do CallAnalysisController"""
    
    @pytest.fixture
    def client(self):
        """Cliente de teste FastAPI"""
        from fastapi import FastAPI
        app = FastAPI()
        app.include_router(router)
        return TestClient(app)
    
    @pytest.fixture
    def sample_call_id(self):
        """UUID de exemplo para testes"""
        return uuid4()
    
    @pytest.fixture
    def mock_repository(self):
        """Mock do CallRepository"""
        mock_repo = Mock()
        mock_repo.search_calls_by_content = Mock()
        mock_repo.get_call_statistics = Mock()
        mock_repo.get_call_analysis = Mock()
        return mock_repo
    
    @pytest.fixture
    def mock_db_session(self, mock_repository):
        """Mock da sessão do banco com repository"""
        mock_session = Mock()
        with patch('api.controllers.call_analysis_controller.CallRepository', return_value=mock_repository):
            yield mock_session

    @pytest.mark.unit
    @pytest.mark.api
    def test_search_calls_success(self, client, mock_db_session, mock_repository):
        """Testa busca de chamadas com sucesso"""
        # Arrange
        mock_repository.search_calls_by_content.return_value = [
            {
                "id": str(uuid4()),
                "filename": "test_call.wav",
                "overall_score": 0.85,
                "transcript": "Cliente precisa de ajuda"
            }
        ]
        
        with patch('api.controllers.call_analysis_controller.get_db', return_value=mock_db_session):
            # Act
            response = client.get("/v1/calls/search?query=cliente&limit=5")
            
            # Assert
            assert response.status_code == status.HTTP_200_OK
            data = response.json()
            assert data["query"] == "cliente"
            assert data["total_found"] == 1
            assert len(data["results"]) == 1
            assert "Cliente precisa de ajuda" in data["results"][0]["transcript"]
            
            mock_repository.search_calls_by_content.assert_called_once_with("cliente", 5)

    @pytest.mark.unit
    @pytest.mark.api
    def test_search_calls_empty_results(self, client, mock_db_session, mock_repository):
        """Testa busca sem resultados"""
        # Arrange
        mock_repository.search_calls_by_content.return_value = []
        
        with patch('api.controllers.call_analysis_controller.get_db', return_value=mock_db_session):
            # Act
            response = client.get("/v1/calls/search?query=inexistente&limit=5")
            
            # Assert
            assert response.status_code == status.HTTP_200_OK
            data = response.json()
            assert data["query"] == "inexistente"
            assert data["total_found"] == 0
            assert data["results"] == []

    @pytest.mark.unit
    @pytest.mark.api
    def test_search_calls_invalid_query_too_short(self, client, mock_db_session):
        """Testa busca com query muito curta"""
        with patch('api.controllers.call_analysis_controller.get_db', return_value=mock_db_session):
            # Act
            response = client.get("/v1/calls/search?query=a&limit=5")
            
            # Assert
            assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY

    @pytest.mark.unit
    @pytest.mark.api
    def test_search_calls_invalid_limit(self, client, mock_db_session):
        """Testa busca com limit inválido"""
        with patch('api.controllers.call_analysis_controller.get_db', return_value=mock_db_session):
            # Act
            response = client.get("/v1/calls/search?query=teste&limit=0")
            
            # Assert
            assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY

    @pytest.mark.unit
    @pytest.mark.api
    def test_get_call_statistics_success(self, client, mock_db_session, mock_repository):
        """Testa endpoint de estatísticas com sucesso"""
        # Arrange
        mock_repository.get_call_statistics.return_value = {
            "total_calls": 10,
            "average_overall_score": 0.85,
            "average_greeting_score": 0.90,
            "average_resolution_score": 0.80
        }
        
        with patch('api.controllers.call_analysis_controller.get_db', return_value=mock_db_session):
            # Act
            response = client.get("/v1/calls/stats")
            
            # Assert
            assert response.status_code == status.HTTP_200_OK
            data = response.json()
            assert data["statistics"]["total_calls"] == 10
            assert data["statistics"]["average_overall_score"] == 0.85
            assert "Estatísticas calculadas com sucesso" in data["message"]

    @pytest.mark.unit
    @pytest.mark.api
    def test_get_call_analysis_by_id_success(self, client, mock_db_session, mock_repository, sample_call_id):
        """Testa busca por ID com sucesso"""
        # Arrange
        mock_repository.get_call_analysis.return_value = {
            "id": str(sample_call_id),
            "filename": "test_call.wav",
            "overall_score": 0.85,
            "transcript": "Transcrição completa"
        }
        
        with patch('api.controllers.call_analysis_controller.get_db', return_value=mock_db_session):
            # Act
            response = client.get(f"/v1/calls/{sample_call_id}")
            
            # Assert
            assert response.status_code == status.HTTP_200_OK
            data = response.json()
            assert data["analysis"]["id"] == str(sample_call_id)
            assert data["analysis"]["filename"] == "test_call.wav"
            assert "Análise recuperada com sucesso" in data["message"]

    @pytest.mark.unit
    @pytest.mark.api
    def test_get_call_analysis_by_id_not_found(self, client, mock_db_session, mock_repository, sample_call_id):
        """Testa busca por ID inexistente"""
        # Arrange
        mock_repository.get_call_analysis.return_value = None
        
        with patch('api.controllers.call_analysis_controller.get_db', return_value=mock_db_session):
            # Act
            response = client.get(f"/v1/calls/{sample_call_id}")
            
            # Assert
            assert response.status_code == status.HTTP_404_NOT_FOUND
            data = response.json()
            assert f"Análise {sample_call_id} não encontrada" in data["detail"]

    @pytest.mark.unit
    @pytest.mark.api
    def test_list_recent_calls_success(self, client, mock_db_session):
        """Testa listagem de chamadas recentes"""
        # Arrange
        mock_call1 = Mock()
        mock_call1.to_dict.return_value = {
            "id": str(uuid4()),
            "filename": "call1.wav",
            "overall_score": 0.85
        }
        
        mock_call2 = Mock()
        mock_call2.to_dict.return_value = {
            "id": str(uuid4()),
            "filename": "call2.wav", 
            "overall_score": 0.92
        }
        
        mock_query = Mock()
        mock_query.order_by.return_value = mock_query
        mock_query.count.return_value = 2
        mock_query.offset.return_value = mock_query
        mock_query.limit.return_value = mock_query
        mock_query.all.return_value = [mock_call1, mock_call2]
        
        with patch('api.controllers.call_analysis_controller.get_db', return_value=mock_db_session):
            with patch('api.controllers.call_analysis_controller.CallAnalysis') as mock_model:
                mock_db_session.query.return_value = mock_query
                
                # Act
                response = client.get("/v1/calls/?limit=10")
                
                # Assert
                assert response.status_code == status.HTTP_200_OK
                data = response.json()
                assert data["total"] == 2
                assert data["count"] == 2
                assert data["limit"] == 10
                assert data["offset"] == 0
                assert len(data["results"]) == 2

    @pytest.mark.unit
    @pytest.mark.api
    def test_rag_health_check_success(self, client, mock_db_session):
        """Testa health check RAG com sucesso"""
        # Arrange
        mock_query = Mock()
        mock_query.count.return_value = 5
        mock_db_session.query.return_value = mock_query
        mock_db_session.execute.return_value.scalar.return_value = 5
        
        with patch('api.controllers.call_analysis_controller.get_db', return_value=mock_db_session):
            # Act
            response = client.get("/v1/calls/health/rag")
            
            # Assert
            assert response.status_code == status.HTTP_200_OK
            data = response.json()
            assert data["health"]["status"] == "healthy"
            assert data["health"]["postgresql"] == "connected"
            assert data["health"]["total_analyses"] == 5
            assert data["health"]["searchable_analyses"] == 5
            assert "Sistema RAG funcionando corretamente" in data["message"]

    @pytest.mark.unit
    @pytest.mark.api
    def test_search_calls_repository_error(self, client, mock_db_session, mock_repository):
        """Testa erro no repositório durante busca"""
        # Arrange
        mock_repository.search_calls_by_content.side_effect = Exception("Database error")
        
        with patch('api.controllers.call_analysis_controller.get_db', return_value=mock_db_session):
            # Act
            response = client.get("/v1/calls/search?query=teste&limit=5")
            
            # Assert
            assert response.status_code == status.HTTP_500_INTERNAL_SERVER_ERROR
            data = response.json()
            assert "Erro na busca textual" in data["detail"]

    @pytest.mark.unit
    @pytest.mark.api
    def test_statistics_repository_error(self, client, mock_db_session, mock_repository):
        """Testa erro no repositório durante cálculo de estatísticas"""
        # Arrange
        mock_repository.get_call_statistics.side_effect = Exception("Calculation error")
        
        with patch('api.controllers.call_analysis_controller.get_db', return_value=mock_db_session):
            # Act
            response = client.get("/v1/calls/stats")
            
            # Assert
            assert response.status_code == status.HTTP_500_INTERNAL_SERVER_ERROR
            data = response.json()
            assert "Erro calculando estatísticas" in data["detail"]

    @pytest.mark.unit
    @pytest.mark.api
    def test_list_calls_pagination(self, client, mock_db_session):
        """Testa paginação na listagem de chamadas"""
        # Arrange
        mock_query = Mock()
        mock_query.order_by.return_value = mock_query
        mock_query.count.return_value = 25  # Total de 25 registros
        mock_query.offset.return_value = mock_query
        mock_query.limit.return_value = mock_query
        mock_query.all.return_value = []  # Página vazia para simplificar
        
        with patch('api.controllers.call_analysis_controller.get_db', return_value=mock_db_session):
            with patch('api.controllers.call_analysis_controller.CallAnalysis'):
                mock_db_session.query.return_value = mock_query
                
                # Act
                response = client.get("/v1/calls/?limit=10&offset=20")
                
                # Assert
                assert response.status_code == status.HTTP_200_OK
                data = response.json()
                assert data["total"] == 25
                assert data["limit"] == 10
                assert data["offset"] == 20
                assert data["count"] == 0  # Terceira página vazia
                
                # Verifica se pagination foi aplicada corretamente
                mock_query.offset.assert_called_with(20)
                mock_query.limit.assert_called_with(10)


class TestCallAnalysisControllerEdgeCases:
    """Testes para casos extremos do controller"""
    
    @pytest.mark.unit
    @pytest.mark.api
    def test_search_with_special_characters(self):
        """Testa busca com caracteres especiais"""
        # Este teste validaria como o sistema lida com:
        # - Acentos portugueses
        # - Caracteres especiais (@, #, %, etc.)
        # - Queries muito longas
        # - SQL injection attempts
        pytest.skip("Implementar validação de caracteres especiais")
    
    @pytest.mark.unit 
    @pytest.mark.api
    def test_concurrent_requests_handling(self):
        """Testa handling de múltiplas requisições simultâneas"""
        # Este teste validaria:
        # - Múltiplas buscas simultâneas
        # - Pool de conexões do banco
        # - Rate limiting se aplicável
        pytest.skip("Implementar teste de concorrência")