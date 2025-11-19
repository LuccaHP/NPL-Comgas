"""
Repository para análises de chamadas - PostgreSQL Implementation
Implementa persistência real em PostgreSQL com SQLAlchemy 2.0
Inclui métodos para processamento assíncrono
"""

from uuid import UUID, UUID as UUIDType, uuid4
from typing import Dict, Any, List, Optional
from sqlalchemy.orm import Session
from sqlalchemy import text
from datetime import datetime

from api.database.connection import get_db
from api.models.call_analysis import CallAnalysis


class CallRepository:
    """
    Repository para persistência de análises de chamadas
    Substitui mock Pinecone por PostgreSQL real
    Inclui suporte para processamento assíncrono
    """
    
    def __init__(self, db: Session = None):
        self.db = db or next(get_db())
    
    async def save_call_analysis(self, call_id: UUIDType, metadata: Dict[str, Any], score: float, full_transcript: str) -> Dict[str, Any]:
        """
        Salva análise de chamada no PostgreSQL
        
        Mantém interface original para compatibilidade com audio_processing_service.py linha 205
        
        Args:
            call_id: UUID da chamada
            metadata: Dict com metadados extraídos do arquivo
            score: Score calculado pelo NLP service
            full_transcript: Transcrição completa da chamada
            
        Returns:
            Dict com status da operação
        """
        try:
            print(f"\n--- ✅ [REAL] Salvando no PostgreSQL ---")
            print(f"  -> Call ID (input): {call_id}")

            # Garantir que o ID salvo seja um UUID válido
            try:
                parsed_id: UUID = call_id if isinstance(call_id, UUID) else UUID(str(call_id))
            except (ValueError, TypeError):
                parsed_id = uuid4()
            print(f"  -> Call ID (uuid): {parsed_id}")
            print(f"  -> Score: {score}")
            print(f"  -> Transcript: {full_transcript[:100]}...")
            
            # Criar registro CallAnalysis
            # Adaptar formato atual para schema RAG
            # Garantir filename nos metadados
            filename_value = metadata.get('filename')
            
            # Normalize score: NLP service returns 0-10, DB expects 0-1
            normalized_score = score / 10.0 if score > 1 else score
            normalized_score = max(0.0, min(1.0, normalized_score))  # Clamp to 0-1

            call_analysis = CallAnalysis(
                id=parsed_id,
                filename=filename_value,
                duration_seconds=metadata.get('duration'),
                transcript_full=full_transcript,
                overall_score=normalized_score,
                searchable_content=full_transcript,  # Para busca RAG
                # Campos específicos podem ser None por enquanto
                speaker_count=metadata.get('speaker_count'),
                watson_confidence=metadata.get('watson_confidence'),
                total_criteria_count=metadata.get('total_criteria'),
                passed_criteria_count=metadata.get('passed_criteria'),
                failed_criteria_count=metadata.get('failed_criteria')
            )
            
            # Salvar no PostgreSQL
            self.db.add(call_analysis)
            self.db.commit()
            self.db.refresh(call_analysis)
            
            print(f"  -> ✅ Dados salvos no PostgreSQL: ID {call_analysis.id}")
            print(f"  -> ✅ Usando PostgreSQL RAG (substituiu Pinecone)")
            print("------------------------------------------\n")
            
            return {
                "status": "success",
                "id": str(call_analysis.id),
                "message": "Call analysis saved to PostgreSQL",
                "timestamp": call_analysis.created_at.isoformat() if call_analysis.created_at else None
            }
            
        except Exception as e:
            self.db.rollback()
            print(f"  -> ❌ Erro salvando no PostgreSQL: {e}")
            print("------------------------------------------\n")
            raise e
    
    def get_call_analysis(self, call_id: UUID) -> Optional[Dict[str, Any]]:
        """
        Busca análise por ID - Para RAG futuro
        """
        try:
            analysis = self.db.query(CallAnalysis).filter(
                CallAnalysis.id == call_id
            ).first()
            
            if analysis:
                return analysis.to_dict()
            return None
            
        except Exception as e:
            print(f"Erro buscando análise {call_id}: {e}")
            return None
    
    def search_calls_by_content(self, query: str, limit: int = 10) -> List[Dict[str, Any]]:
        """
        Busca textual para sistema RAG
        Usa índice full-text PostgreSQL
        """
        try:
            # Busca usando full-text search PostgreSQL
            results = self.db.query(CallAnalysis).filter(
                text("to_tsvector('portuguese', searchable_content) @@ plainto_tsquery('portuguese', :query)")
            ).params(query=query).limit(limit).all()
            
            return [result.to_dict() for result in results]
            
        except Exception as e:
            print(f"Erro na busca textual: {e}")
            return []
    
    def get_call_statistics(self) -> Dict[str, Any]:
        """
        Estatísticas completas para dashboard/relatórios
        Inclui métricas agregadas, distribuição temporal e análise de conteúdo
        """
        try:
            total_calls = self.db.query(CallAnalysis).count()
            
            if total_calls == 0:
                return {
                    "total_calls": 0,
                    "average_score": 0.0,
                    "average_duration_seconds": 0,
                    "score_distribution": {},
                    "most_repeated_words": [],
                    "sentiment_over_time": [],
                    "calls_per_day": []
                }
            
            # Score médio
            avg_score = self.db.execute(
                text("SELECT AVG(overall_score) FROM call_analysis")
            ).scalar()
            
            # Duração média
            avg_duration = self.db.execute(
                text("SELECT AVG(duration_seconds) FROM call_analysis WHERE duration_seconds IS NOT NULL")
            ).scalar()
            
            # Chamadas por dia (últimos 30 dias)
            calls_per_day_query = text("""
                SELECT 
                    DATE(created_at) as date,
                    COUNT(*) as count
                FROM call_analysis
                WHERE created_at >= CURRENT_DATE - INTERVAL '30 days'
                GROUP BY DATE(created_at)
                ORDER BY date ASC
            """)
            calls_per_day = [
                {"date": str(row[0]), "count": row[1]}
                for row in self.db.execute(calls_per_day_query)
            ]
            
            # Sentimento ao longo do tempo (score médio por dia)
            # Note: overall_score is stored as 0-1, convert to 0-100 for frontend
            sentiment_over_time_query = text("""
                SELECT 
                    DATE(created_at) as date,
                    AVG(overall_score) * 100 as score
                FROM call_analysis
                WHERE created_at >= CURRENT_DATE - INTERVAL '30 days'
                  AND overall_score IS NOT NULL
                GROUP BY DATE(created_at)
                ORDER BY date ASC
            """)
            sentiment_over_time = [
                {
                    "date": str(row[0]), 
                    "score": float(row[1]) if row[1] else 0.0
                }
                for row in self.db.execute(sentiment_over_time_query)
            ]
            
            # Palavras mais repetidas - análise de transcrições
            most_repeated_words = self._get_most_repeated_words(limit=20)
            
            # Normalize average_score: DB stores 0-1, convert to 0-100 for frontend
            normalized_avg_score = float(avg_score * 100) if avg_score else 0.0
            
            return {
                "total_calls": total_calls,
                "average_score": normalized_avg_score,
                "average_duration_seconds": int(avg_duration) if avg_duration else 0,
                "score_distribution": {
                    # Scores are stored as 0-1 in DB
                    "excellent": self.db.query(CallAnalysis).filter(
                        CallAnalysis.overall_score >= 0.9
                    ).count(),
                    "good": self.db.query(CallAnalysis).filter(
                        (CallAnalysis.overall_score >= 0.7) & (CallAnalysis.overall_score < 0.9)
                    ).count(),
                    "fair": self.db.query(CallAnalysis).filter(
                        (CallAnalysis.overall_score >= 0.5) & (CallAnalysis.overall_score < 0.7)
                    ).count(),
                    "poor": self.db.query(CallAnalysis).filter(
                        CallAnalysis.overall_score < 0.5
                    ).count()
                },
                "most_repeated_words": most_repeated_words,
                "sentiment_over_time": sentiment_over_time,
                "calls_per_day": calls_per_day
            }
            
        except Exception as e:
            print(f"Erro calculando estatísticas: {e}")
            import traceback
            traceback.print_exc()
            return {"error": str(e)}
    
    def _get_most_repeated_words(self, limit: int = 20) -> List[Dict[str, Any]]:
        """
        Analisa transcrições e retorna palavras mais frequentes
        Usa PostgreSQL para análise textual eficiente
        """
        try:
            # Query PostgreSQL para extrair palavras mais comuns
            # Remove stopwords comuns em português e palavras muito curtas
            word_freq_query = text("""
                WITH words AS (
                    SELECT 
                        unnest(
                            regexp_split_to_array(
                                lower(searchable_content), 
                                E'\\\\s+'
                            )
                        ) as word
                    FROM call_analysis
                    WHERE searchable_content IS NOT NULL
                )
                SELECT 
                    word,
                    COUNT(*) as count
                FROM words
                WHERE 
                    length(word) >= 4
                    AND word NOT IN (
                        'para', 'com', 'por', 'que', 'uma', 'como', 
                        'seu', 'sua', 'mais', 'isso', 'esse', 'esta',
                        'está', 'não', 'sim', 'pode', 'fazer', 'aqui'
                    )
                    AND word ~ '^[a-záàâãéèêíïóôõöúçñ]+$'
                GROUP BY word
                ORDER BY count DESC
                LIMIT :limit
            """)
            
            results = self.db.execute(word_freq_query, {"limit": limit})
            return [
                {"word": row[0], "count": row[1]}
                for row in results
            ]
            
        except Exception as e:
            print(f"Erro analisando palavras frequentes: {e}")
            # Retornar lista vazia em caso de erro
            return []


# Função compatível com sistema atual (import direto)
# Cria instância repository com DB session automática
def get_call_repository() -> CallRepository:
    """
    Factory function para manter compatibilidade
    Usado pelo audio_processing_service.py
    """
    db = next(get_db())
    return CallRepository(db)


# Função async compatível - mantém interface original
async def save_call_analysis(call_id: UUID, metadata: Dict[str, Any], score: float, full_transcript: str):
    """
    Função de compatibilidade - mantém interface exata
    Usado por audio_processing_service.py linha 205
    """
    repository = get_call_repository()
    return await repository.save_call_analysis(call_id, metadata, score, full_transcript)


# ================================
# Async Processing Extensions
# ================================

async def create_call_analysis_async(
    id: UUID,
    filename: str,
    processing_status: str = "pending",
    upload_timestamp: datetime = None,
    **kwargs
) -> Dict[str, Any]:
    """
    Create a new call analysis record for async processing
    """
    repository = get_call_repository()
    return await repository.create_call_analysis(
        id=id,
        filename=filename,
        processing_status=processing_status,
        upload_timestamp=upload_timestamp,
        **kwargs
    )


async def update_call_analysis_async(analysis_id: UUID, **update_fields) -> Dict[str, Any]:
    """
    Update call analysis record with processing status and results
    """
    repository = get_call_repository()
    return await repository.update_call_analysis(analysis_id, **update_fields)


async def get_call_analysis_by_task_id_async(task_id: str) -> Optional[Dict[str, Any]]:
    """
    Get call analysis by task_id for status checking
    """
    repository = get_call_repository()
    return await repository.get_call_analysis_by_task_id(task_id)


async def get_processing_statistics_async() -> Dict[str, Any]:
    """
    Get statistics about async processing tasks
    """
    repository = get_call_repository()
    return await repository.get_processing_statistics()

