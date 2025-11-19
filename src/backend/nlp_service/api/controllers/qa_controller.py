from fastapi import APIRouter
from typing import List, Tuple
import concurrent.futures
import time
import logging
import os

from ..models.schemas import TranscricaoInput, AnaliseOutput, ResultadoCriterio
from ..services.qa_engine import todos_os_criterios
import unicodedata


router = APIRouter(prefix="/qa", tags=["Quality Assurance"])
logger = logging.getLogger("qa_engine")


@router.post(
    "/analisar",
    response_model=AnaliseOutput,
    summary="Executa a análise de QA sobre uma transcrição",
    description=(
        "Recebe uma transcrição segmentada (cliente/atendente) e executa o conjunto de critérios de QA. "
        "Retorna o detalhamento de cada critério, bem como contagens agregadas."
    ),
)
def analisar_transcricao(payload: TranscricaoInput) -> AnaliseOutput:
    max_workers_env = os.getenv("QA_MAX_WORKERS")
    if max_workers_env and max_workers_env.isdigit():
        max_workers = int(max_workers_env)
    else:
        cpu = os.cpu_count() or 1
        max_workers = min(32, cpu + 2)

    def _exec(idx_criterio: int) -> Tuple[int, ResultadoCriterio, float]:
        criterio = todos_os_criterios[idx_criterio]
        t0 = time.perf_counter()
        try:
            r = criterio.verificar(payload)
            dt_ms = (time.perf_counter() - t0) * 1000
            logger.info(
                "qa.criterio.done id=%s desc=\"%s\" duration_ms=%.1f",
                getattr(criterio, "criterio_id", str(idx_criterio)),
                getattr(criterio, "descricao", criterio.__class__.__name__),
                dt_ms,
            )
            return idx_criterio, r, dt_ms
        except Exception as e:
            dt_ms = (time.perf_counter() - t0) * 1000
            logger.exception(
                "qa.criterio.error id=%s desc=\"%s\" duration_ms=%.1f err=%s",
                getattr(criterio, "criterio_id", str(idx_criterio)),
                getattr(criterio, "descricao", criterio.__class__.__name__),
                dt_ms,
                str(e),
            )
            r_fallback = ResultadoCriterio(
                criterio_id=getattr(criterio, "criterio_id", str(idx_criterio)),
                descricao=getattr(criterio, "descricao", criterio.__class__.__name__),
                status="Não Aplicável",
                justificativa="Erro interno ao avaliar o critério.",
            )
            return idx_criterio, r_fallback, dt_ms

    t_start = time.perf_counter()
    resultados_ordered: List[ResultadoCriterio] = [None] * len(todos_os_criterios)  # type: ignore
    durations_ms: List[float] = [0.0] * len(todos_os_criterios)
    with concurrent.futures.ThreadPoolExecutor(max_workers=max_workers) as executor:
        futures = [executor.submit(_exec, i) for i in range(len(todos_os_criterios))]
        for fut in concurrent.futures.as_completed(futures):
            idx, res, dt = fut.result()
            resultados_ordered[idx] = res
            durations_ms[idx] = dt
    total_ms = (time.perf_counter() - t_start) * 1000
    slowest_idx = max(range(len(durations_ms)), key=lambda i: durations_ms[i]) if durations_ms else -1
    if slowest_idx >= 0:
        crit = todos_os_criterios[slowest_idx]
        logger.info(
            "qa.batch.done criterios=%d total_ms=%.1f slowest_id=%s slowest_desc=\"%s\" slowest_ms=%.1f",
            len(todos_os_criterios),
            total_ms,
            getattr(crit, "criterio_id", str(slowest_idx)),
            getattr(crit, "descricao", crit.__class__.__name__),
            durations_ms[slowest_idx],
        )
    resultados: List[ResultadoCriterio] = resultados_ordered  # keep name for below logic
    def _norm(s: str) -> str:
        s_nfkd = unicodedata.normalize("NFKD", s)
        s_noacc = "".join(c for c in s_nfkd if not unicodedata.combining(c))
        return s_noacc.lower().strip()
    labels = [_norm(r.status) for r in resultados]
    atendidos = sum(1 for l in labels if l == "atendido")
    nao_atendidos = sum(1 for l in labels if l == "nao atendido")
    nao_aplicaveis = sum(1 for l in labels if l == "nao aplicavel")
    return AnaliseOutput(
        id=payload.id,
        id_cliente=payload.id_cliente,
        id_atendente=payload.id_atendente,
        date=payload.date,
        resultados=resultados,
        atendidos=atendidos,
        nao_atendidos=nao_atendidos,
        nao_aplicaveis=nao_aplicaveis,
    )



