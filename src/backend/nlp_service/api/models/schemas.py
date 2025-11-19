from pydantic import BaseModel, Field, validator
from typing import List, Literal, Optional
from datetime import datetime
from uuid import UUID

class TranscriptSegment(BaseModel):
    segment: str
    atendente: bool = Field(..., description="True se o locutor for o atendente, False se for o cliente.")
    start_time: float
    end_time: float
    delta_pitch: float = Field(..., description="Variação de tom/volume do início ao fim do segmento. Positivo = aumentou, negativo = diminuiu, próximo de 0 = constante.")

class FormattedTranscript(BaseModel):
    id: UUID
    id_cliente: str
    id_atendente: str
    date: datetime
    transcript: List[TranscriptSegment]
    full_text: str = Field(..., description="A transcrição completa concatenada, para facilitar análises.")

class ProcessingResult(BaseModel):
    call_id: str = Field(..., description="Identificador único da chamada baseado no nome do arquivo.")
    transcript_id: UUID = Field(..., description="ID UUID da transcrição processada.")
    analysis_score: float = Field(..., description="Score de qualidade calculado pela lógica de negócio.")
    formatted_transcript: FormattedTranscript

# ====== QA: Modelos específicos do mecanismo de critérios ======

class Segmento(BaseModel):
    segment: str = Field(..., description="Texto da fala transcrita")
    atendente: bool = Field(..., description="True para atendente; False para cliente")
    start_time: float = Field(..., description="Início em segundos")
    end_time: float = Field(..., description="Fim em segundos")
    delta_pitch: Optional[float] = Field(None, description="Variação de tom estimada")

    @validator("segment")
    def _strip_segment(cls, v: str) -> str:
        return v.strip()


class TranscricaoInput(BaseModel):
    id: UUID
    id_cliente: str
    id_atendente: str
    date: datetime
    transcript: List[Segmento]


StatusCriterio = Literal["Atendido", "Não Atendido", "Não Aplicável"]


class ResultadoCriterio(BaseModel):
    criterio_id: str
    descricao: str
    status: StatusCriterio
    justificativa: str


class AnaliseOutput(BaseModel):
    id: UUID
    id_cliente: str
    id_atendente: str
    date: datetime
    resultados: List[ResultadoCriterio]
    atendidos: int
    nao_atendidos: int
    nao_aplicaveis: int
