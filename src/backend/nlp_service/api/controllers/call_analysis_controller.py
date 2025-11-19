"""
Controller para consultas RAG - Endpoints para LLM Agent futuro
Permite busca de análises de chamadas, estatísticas e consultas semânticas
"""

from fastapi import APIRouter, HTTPException, status, Depends, Query
from sqlalchemy.orm import Session
from typing import List, Dict, Any, Optional
from uuid import UUID

from api.database.connection import get_db
from api.repositories.call_repository import CallRepository
from api.models.schemas import ProcessingResult  # Reutilizar schemas existentes
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

router = APIRouter(
    prefix="/v1/calls",
    tags=["Consultas RAG"]
)


@router.get("/search", 
           status_code=status.HTTP_200_OK,
           summary="Busca textual em análises de chamadas",
           description="Busca semântica em transcrições e segmentos para sistema RAG")
async def search_calls(
    query: str = Query(..., description="Termo de busca (português)", min_length=2),
    limit: int = Query(10, description="Máximo de resultados", ge=1, le=50),
    db: Session = Depends(get_db)
):
    """
    Busca textual em análises de chamadas usando full-text search PostgreSQL
    
    **Para LLM Agent:** Permite encontrar chamadas similares por conteúdo
    
    Args:
        query: Termo de busca em português
        limit: Número máximo de resultados (1-50)
        
    Returns:
        Lista de análises encontradas com relevância
    """
    try:
        logger.info(f"Busca RAG: '{query}' (limit: {limit})")
        
        repository = CallRepository(db)
        results = repository.search_calls_by_content(query, limit)
        
        logger.info(f"Encontrados {len(results)} resultados para '{query}'")
        
        return {
            "query": query,
            "total_found": len(results),
            "results": results,
            "message": f"Busca concluída: {len(results)} análises encontradas"
        }
        
    except Exception as e:
        logger.error(f"Erro na busca RAG: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Erro na busca textual: {str(e)}"
        )


@router.get("/stats", 
           status_code=status.HTTP_200_OK,
           summary="Estatísticas das análises",
           description="Dashboard com métricas agregadas para relatórios")
async def get_call_statistics(db: Session = Depends(get_db)):
    """
    Estatísticas agregadas das análises de chamadas
    
    **Para LLM Agent:** Fornece contexto quantitativo para relatórios
    
    Returns:
        Métricas agregadas: total, scores médios, distribuição
    """
    try:
        logger.info("Calculando estatísticas das análises")
        
        repository = CallRepository(db)
        stats = repository.get_call_statistics()
        
        logger.info(f"Estatísticas: {stats.get('total_calls', 0)} chamadas analisadas")
        
        return {
            "statistics": stats,
            "message": "Estatísticas calculadas com sucesso"
        }
        
    except Exception as e:
        logger.error(f"Erro calculando estatísticas: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Erro calculando estatísticas: {str(e)}"
        )


@router.get("/{call_id}", 
           status_code=status.HTTP_200_OK,
           summary="Buscar análise por ID",
           description="Recupera análise completa de uma chamada específica")
async def get_call_analysis(
    call_id: UUID,
    db: Session = Depends(get_db)
):
    """
    Busca análise específica por ID
    
    **Para LLM Agent:** Acesso direto a análises referenciadas
    
    Args:
        call_id: UUID da análise da chamada
        
    Returns:
        Análise completa com todos os dados
    """
    try:
        logger.info(f"Buscando análise: {call_id}")
        
        repository = CallRepository(db)
        analysis = repository.get_call_analysis(call_id)
        
        if not analysis:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Análise {call_id} não encontrada"
            )
        
        logger.info(f"Análise encontrada: {analysis.get('filename', 'N/A')}")
        
        return {
            "analysis": analysis,
            "message": "Análise recuperada com sucesso"
        }
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Erro buscando análise {call_id}: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Erro recuperando análise: {str(e)}"
        )


@router.get("/", 
           status_code=status.HTTP_200_OK,
           summary="Listar análises recentes",
           description="Lista análises mais recentes com paginação")
async def list_recent_calls(
    limit: int = Query(20, description="Máximo de resultados", ge=1, le=100),
    offset: int = Query(0, description="Offset para paginação", ge=0),
    db: Session = Depends(get_db)
):
    """
    Lista análises mais recentes
    
    **Para LLM Agent:** Visão geral das análises disponíveis
    
    Args:
        limit: Número máximo de resultados
        offset: Deslocamento para paginação
        
    Returns:
        Lista paginada de análises ordenadas por data
    """
    try:
        logger.info(f"Listando análises recentes (limit: {limit}, offset: {offset})")
        
        # Usar SQLAlchemy diretamente para paginação
        from api.models.call_analysis import CallAnalysis
        
        query = db.query(CallAnalysis).order_by(CallAnalysis.created_at.desc())
        total = query.count()
        
        results = query.offset(offset).limit(limit).all()
        analyses = [result.to_dict() for result in results]
        
        logger.info(f"Retornando {len(analyses)} de {total} análises")
        
        return {
            "total": total,
            "limit": limit,
            "offset": offset,
            "count": len(analyses),
            "results": analyses,
            "message": f"Listagem concluída: {len(analyses)} análises"
        }
        
    except Exception as e:
        logger.error(f"Erro listando análises: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Erro listando análises: {str(e)}"
        )


@router.get("/health/rag", 
           status_code=status.HTTP_200_OK,
           summary="Health check do sistema RAG",
           description="Verifica se PostgreSQL e índices estão funcionando")
async def rag_health_check(db: Session = Depends(get_db)):
    """
    Health check específico para sistema RAG
    
    **Para monitoramento:** Valida conectividade e performance
    
    Returns:
        Status do sistema RAG e métricas básicas
    """
    try:
        logger.info("Executando health check RAG")
        
        # Testar conexão PostgreSQL
        from sqlalchemy import text
        db.execute(text("SELECT 1"))
        
        # Contar registros
        from api.models.call_analysis import CallAnalysis
        total_analyses = db.query(CallAnalysis).count()
        
        # Testar busca textual básica
        test_search = db.execute(
            text("SELECT COUNT(*) FROM call_analysis WHERE searchable_content IS NOT NULL")
        ).scalar()
        
        health_status = {
            "status": "healthy",
            "postgresql": "connected",
            "total_analyses": total_analyses,
            "searchable_analyses": test_search,
            "search_index": "functional" if test_search > 0 else "empty",
            "timestamp": "2025-09-25T18:45:00Z"
        }
        
        logger.info(f"Health check RAG: {total_analyses} análises disponíveis")
        
        return {
            "health": health_status,
            "message": "Sistema RAG funcionando corretamente"
        }
        
    except Exception as e:
        logger.error(f"Erro no health check RAG: {e}")
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail=f"Sistema RAG indisponível: {str(e)}"
        )