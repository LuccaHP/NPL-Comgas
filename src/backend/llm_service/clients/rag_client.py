"""
Cliente HTTP para comunicação com endpoints RAG do NLP Service
Permite ao LLM service acessar dados reais do PostgreSQL
"""

import httpx
import logging
from typing import Dict, List, Optional, Any
from uuid import UUID
import os

logger = logging.getLogger(__name__)


class RAGClient:
    """Cliente HTTP para endpoints RAG do NLP Service"""
    
    def __init__(self):
        # URL do NLP Service (container para container)
        self.base_url = os.getenv("NLP_SERVICE_URL", "http://nlp_service:8000")
        self.timeout = 30.0
        
        logger.info(f"RAGClient inicializado: {self.base_url}")
    
    async def get_statistics(self) -> Dict[str, Any]:
        """
        Busca estatísticas agregadas das análises
        
        Returns:
            Dict com métricas: total_calls, avg_score, distribuição, etc.
        """
        try:
            async with httpx.AsyncClient(timeout=self.timeout) as client:
                response = await client.get(f"{self.base_url}/api/v1/calls/stats")
                response.raise_for_status()
                
                data = response.json()
                logger.info(f"Estatísticas obtidas: {data.get('statistics', {}).get('total_calls', 0)} chamadas")
                
                return data.get('statistics', {})
                
        except httpx.HTTPStatusError as e:
            logger.error(f"Erro HTTP ao buscar estatísticas: {e.response.status_code}")
            raise Exception(f"Falha ao buscar estatísticas: HTTP {e.response.status_code}")
        except Exception as e:
            logger.error(f"Erro ao buscar estatísticas: {e}")
            raise Exception(f"Erro de conexão com sistema RAG: {str(e)}")
    
    async def get_call_analysis(self, call_id: str) -> Dict[str, Any]:
        """
        Busca análise específica por call_id
        
        Args:
            call_id: UUID da análise da chamada
            
        Returns:
            Dict com análise completa: transcrição, scores, critérios QA
        """
        try:
            # Validar se call_id parece um UUID
            try:
                UUID(call_id)
            except ValueError:
                raise Exception(f"call_id inválido: {call_id} não é um UUID válido")
            
            async with httpx.AsyncClient(timeout=self.timeout) as client:
                response = await client.get(f"{self.base_url}/api/v1/calls/{call_id}")
                response.raise_for_status()
                
                data = response.json()
                analysis = data.get('analysis', {})
                
                logger.info(f"Análise obtida para {call_id}: {analysis.get('filename', 'N/A')}")
                
                return analysis
                
        except httpx.HTTPStatusError as e:
            if e.response.status_code == 404:
                raise Exception(f"Chamada {call_id} não encontrada no sistema")
            logger.error(f"Erro HTTP ao buscar análise {call_id}: {e.response.status_code}")
            raise Exception(f"Falha ao buscar análise: HTTP {e.response.status_code}")
        except Exception as e:
            if "call_id inválido" in str(e) or "não encontrada" in str(e):
                raise  # Re-raise validation errors
            logger.error(f"Erro ao buscar análise {call_id}: {e}")
            raise Exception(f"Erro de conexão com sistema RAG: {str(e)}")
    
    async def search_calls(self, query: str, limit: int = 10) -> List[Dict[str, Any]]:
        """
        Busca textual em análises de chamadas
        
        Args:
            query: Termo de busca em português
            limit: Máximo de resultados
            
        Returns:
            Lista de análises encontradas
        """
        try:
            if len(query.strip()) < 2:
                raise Exception("Query de busca deve ter pelo menos 2 caracteres")
            
            async with httpx.AsyncClient(timeout=self.timeout) as client:
                params = {"query": query, "limit": limit}
                response = await client.get(f"{self.base_url}/api/v1/calls/search", params=params)
                response.raise_for_status()
                
                data = response.json()
                results = data.get('results', [])
                
                logger.info(f"Busca '{query}': {len(results)} resultados encontrados")
                
                return results
                
        except httpx.HTTPStatusError as e:
            logger.error(f"Erro HTTP na busca '{query}': {e.response.status_code}")
            raise Exception(f"Falha na busca textual: HTTP {e.response.status_code}")
        except Exception as e:
            if "deve ter pelo menos" in str(e):
                raise  # Re-raise validation errors
            logger.error(f"Erro na busca '{query}': {e}")
            raise Exception(f"Erro de conexão com sistema RAG: {str(e)}")
    
    async def list_recent_calls(self, limit: int = 10) -> List[Dict[str, Any]]:
        """
        Lista análises mais recentes
        
        Args:
            limit: Máximo de resultados
            
        Returns:
            Lista de análises ordenadas por data
        """
        try:
            async with httpx.AsyncClient(timeout=self.timeout) as client:
                params = {"limit": limit}
                response = await client.get(f"{self.base_url}/api/v1/calls/", params=params)
                response.raise_for_status()
                
                data = response.json()
                results = data.get('results', [])
                
                logger.info(f"Listagem recente: {len(results)} análises retornadas")
                
                return results
                
        except httpx.HTTPStatusError as e:
            logger.error(f"Erro HTTP na listagem: {e.response.status_code}")
            raise Exception(f"Falha na listagem: HTTP {e.response.status_code}")
        except Exception as e:
            logger.error(f"Erro na listagem: {e}")
            raise Exception(f"Erro de conexão com sistema RAG: {str(e)}")
    
    async def health_check(self) -> Dict[str, Any]:
        """
        Verifica se sistema RAG está funcionando
        
        Returns:
            Status de saúde do sistema RAG
        """
        try:
            async with httpx.AsyncClient(timeout=10.0) as client:
                response = await client.get(f"{self.base_url}/api/v1/calls/health/rag")
                response.raise_for_status()
                
                data = response.json()
                health = data.get('health', {})
                
                logger.info(f"Health RAG: {health.get('status', 'unknown')}")
                
                return health
                
        except Exception as e:
            logger.error(f"Erro no health check RAG: {e}")
            return {
                "status": "unhealthy",
                "error": str(e),
                "timestamp": "2025-09-25T18:45:00Z"
            }


# Instância singleton global
_rag_client: Optional[RAGClient] = None


def get_rag_client() -> RAGClient:
    """Retorna instância singleton do cliente RAG"""
    global _rag_client
    if _rag_client is None:
        _rag_client = RAGClient()
    return _rag_client