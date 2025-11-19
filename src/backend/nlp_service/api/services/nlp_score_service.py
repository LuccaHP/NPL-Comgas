from api.models.schemas import FormattedTranscript
from api.models.schemas import TranscricaoInput, Segmento
from api.services.qa_engine import todos_os_criterios
import logging
import unicodedata

logger = logging.getLogger(__name__)

async def calculate_score(transcript_data: FormattedTranscript) -> float:
    """
    Calcula o score de qualidade com base no mecanismo de critérios de QA.

    Estratégia:
    - Converte `FormattedTranscript` para `TranscricaoInput` (modelo do QA Engine).
    - Executa todos os critérios registrados.
    - Score simples: proporção de critérios "Atendido" sobre os aplicáveis, escalada para 0-10.
    """
    logger.info(f"Calculando score de QA para a transcrição ID: {transcript_data.id}")

    # 1) Converter para TranscricaoInput
    segmentos = [
        Segmento(
            segment=s.segment,
            atendente=s.atendente,
            start_time=s.start_time,
            end_time=s.end_time,
            delta_pitch=None,
        )
        for s in transcript_data.transcript
    ]
    qa_input = TranscricaoInput(
        id=transcript_data.id,
        id_cliente=transcript_data.id_cliente,
        id_atendente=transcript_data.id_atendente,
        date=transcript_data.date,
        transcript=segmentos,
    )

    # 2) Executar critérios
    resultados = [c.verificar(qa_input) for c in todos_os_criterios]

    # 3) Agregar para score
    def _norm(s: str) -> str:
        s_nfkd = unicodedata.normalize("NFKD", s)
        s_noacc = "".join(c for c in s_nfkd if not unicodedata.combining(c))
        return s_noacc.lower().strip()
    labels = [_norm(r.status) for r in resultados]
    atendidos = sum(1 for l in labels if l == "atendido")
    nao_aplicaveis = sum(1 for l in labels if l == "nao aplicavel")
    aplicaveis = max(1, len(resultados) - nao_aplicaveis)
    proporcao = atendidos / aplicaveis
    score = round(proporcao * 10.0, 2)

    logger.info(
        "Score calculado com base em critérios: total=%d, aplicaveis=%d, atendidos=%d, score=%.2f",
        len(resultados), aplicaveis, atendidos, score,
    )
    return score