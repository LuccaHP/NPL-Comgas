"""
SQLAlchemy models para sistema RAG
Mapeia tabela call_analysis criada na Task 1 para substituir mock Pinecone
"""

from sqlalchemy import Column, Integer, String, Text, DECIMAL, TIMESTAMP, JSON
from sqlalchemy.dialects.postgresql import UUID, JSONB, ARRAY
from sqlalchemy.sql import func
from api.database.connection import Base
import uuid
from datetime import datetime
from typing import List, Dict, Any, Optional


class CallAnalysis(Base):
    """
    Model SQLAlchemy para tabela call_analysis
    Armazena análises completas de chamadas para sistema RAG
    
    Substitui o mock Pinecone fornecendo persistência real PostgreSQL
    """
    __tablename__ = "call_analysis"
    
    # Primary key
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    
    # Referência opcional para tabela chamadas existente
    chamada_id = Column(Integer, nullable=True, index=True)
    
    # Metadados extraídos do arquivo de áudio
    filename = Column(String(255), nullable=True, index=True)
    duration_seconds = Column(Integer, nullable=True)
    upload_timestamp = Column(TIMESTAMP, server_default=func.now())
    
    # Resultados Watson STT (Speech-to-Text)
    transcript_full = Column(Text, nullable=True)
    speaker_count = Column(Integer, nullable=True)
    watson_confidence = Column(DECIMAL(5, 4), nullable=True)  # 0.0000 to 1.0000
    
    # Resultados OpenAI Speaker Mapping
    client_segments = Column(ARRAY(Text), nullable=True)  # Array de textos do cliente
    agent_segments = Column(ARRAY(Text), nullable=True)   # Array de textos do atendente
    openai_confidence = Column(DECIMAL(5, 4), nullable=True)
    
    # Resultados QA Engine (100+ critérios)
    total_criteria_count = Column(Integer, nullable=True)
    passed_criteria_count = Column(Integer, nullable=True)
    failed_criteria_count = Column(Integer, nullable=True)
    overall_score = Column(DECIMAL(3, 2), nullable=True, index=True)  # 0.00 to 1.00
    criteria_results = Column(JSONB, nullable=True)  # Detalhes completos dos critérios
    
    # Campo RAG para busca semântica
    searchable_content = Column(Text, nullable=True)  # Texto otimizado para busca
    # Futuro: content_vector para embeddings vetoriais
    
    # Campos para processamento assíncrono
    processing_status = Column(String(20), default='pending', nullable=False, index=True)
    task_id = Column(String(255), nullable=True, unique=True, index=True)
    retry_count = Column(Integer, default=0, nullable=False)
    error_message = Column(Text, nullable=True)
    started_at = Column(TIMESTAMP, nullable=True)
    completed_at = Column(TIMESTAMP, nullable=True)
    
    # Timestamps de controle
    created_at = Column(TIMESTAMP, server_default=func.now(), index=True)
    updated_at = Column(TIMESTAMP, server_default=func.now(), onupdate=func.now())
    
    def __repr__(self) -> str:
        return f"<CallAnalysis(id={self.id}, filename='{self.filename}', score={self.overall_score})>"
    
    def to_dict(self) -> Dict[str, Any]:
        """
        Converte model para dict para compatibilidade com sistema atual
        Mantém interface similar ao que o mock Pinecone retornava
        
        Note: Converts overall_score from 0-1 (DB format) to 0-100 (API format)
        """
        # Convert score from 0-1 to 0-100 for consistency
        score_normalized = float(self.overall_score) * 100 if self.overall_score else 0.0
        
        return {
            "id": str(self.id),
            "chamada_id": self.chamada_id,
            "filename": self.filename,
            "duration": self.duration_seconds,
            "transcript": self.transcript_full,
            "speaker_count": self.speaker_count,
            "watson_confidence": float(self.watson_confidence) if self.watson_confidence else None,
            "client_segments": self.client_segments or [],
            "agent_segments": self.agent_segments or [],
            "openai_confidence": float(self.openai_confidence) if self.openai_confidence else None,
            "total_criteria": self.total_criteria_count,
            "passed_criteria": self.passed_criteria_count,
            "failed_criteria": self.failed_criteria_count,
            "overall_score": score_normalized,
            "criteria_details": self.criteria_results or {},
            "searchable_content": self.searchable_content,
            "processing_status": self.processing_status,
            "task_id": self.task_id,
            "retry_count": self.retry_count,
            "error_message": self.error_message,
            "started_at": self.started_at.isoformat() if self.started_at else None,
            "completed_at": self.completed_at.isoformat() if self.completed_at else None,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None
        }
    
    def update_processing_status(self, status: str, error_message: str = None) -> None:
        """Update processing status with optional error message"""
        self.processing_status = status
        if error_message:
            self.error_message = error_message
        if status == 'processing' and not self.started_at:
            self.started_at = func.now()
        elif status in ['completed', 'failed']:
            self.completed_at = func.now()
    
    def increment_retry_count(self) -> None:
        """Increment retry count for failed processing attempts"""
        self.retry_count += 1
    
    def is_max_retries_exceeded(self, max_retries: int = 3) -> bool:
        """Check if maximum retry attempts have been exceeded"""
        return self.retry_count >= max_retries
    
    def get_processing_duration(self) -> Optional[float]:
        """Get processing duration in seconds if available"""
        if self.started_at and self.completed_at:
            return (self.completed_at - self.started_at).total_seconds()
        return None
    
    @classmethod
    def from_analysis_data(cls, call_id: str, analysis_data: Dict[str, Any], task_id: str = None) -> 'CallAnalysis':
        """
        Cria instância CallAnalysis a partir dos dados do sistema atual
        Mantém compatibilidade com formato usado por audio_processing_service.py
        
        Args:
            call_id: ID da chamada (pode ser UUID string)
            analysis_data: Dados no formato atual do sistema:
                {
                    "filename": str,
                    "duration": int,
                    "watson_result": {...},
                    "speaker_mapping": {...},
                    "qa_results": {...}
                }
            task_id: Optional task ID for async processing
        """
        # Extrair dados Watson STT
        watson = analysis_data.get("watson_result", {})
        
        # Extrair dados OpenAI Speaker Mapping
        speaker_mapping = analysis_data.get("speaker_mapping", {})
        
        # Extrair dados QA Engine
        qa_results = analysis_data.get("qa_results", {})
        
        # Preparar conteúdo para busca RAG
        full_transcript = watson.get("transcript", "")
        client_text = " ".join(speaker_mapping.get("client_segments", []))
        agent_text = " ".join(speaker_mapping.get("agent_segments", []))
        searchable_content = f"{full_transcript} {client_text} {agent_text}".strip()
        
        # Criar instância
        # Se call_id for UUID válido, usar; senão gerar novo
        try:
            parsed_id = uuid.UUID(call_id) if call_id else uuid.uuid4()
        except (ValueError, TypeError):
            parsed_id = uuid.uuid4()
            
        return cls(
            id=parsed_id,
            filename=analysis_data.get("filename"),
            duration_seconds=analysis_data.get("duration"),
            transcript_full=watson.get("transcript"),
            speaker_count=watson.get("speaker_count"),
            watson_confidence=watson.get("confidence"),
            client_segments=speaker_mapping.get("client_segments", []),
            agent_segments=speaker_mapping.get("agent_segments", []),
            openai_confidence=speaker_mapping.get("confidence"),
            total_criteria_count=qa_results.get("total_count"),
            passed_criteria_count=qa_results.get("passed_count"),
            failed_criteria_count=qa_results.get("failed_count"),
            overall_score=qa_results.get("overall_score"),
            criteria_results=qa_results.get("detailed_results"),
            searchable_content=searchable_content if searchable_content else None,
            task_id=task_id,
            processing_status='completed' if analysis_data else 'pending'
        )