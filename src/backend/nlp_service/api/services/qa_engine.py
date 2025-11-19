import re
import unicodedata
import logging
import time
import threading
from typing import List, Tuple, Optional

from ..models.schemas import (
    TranscricaoInput,
    ResultadoCriterio,
)


def _normalize_text(text: str) -> str:
    text_nfkd = unicodedata.normalize("NFKD", text)
    text_ascii = "".join([c for c in text_nfkd if not unicodedata.combining(c)])
    return text_ascii.lower().strip()


# ===== Optional ML helpers (Transformers) =====
_ZERO_SHOT_PIPELINE = None
_POLITENESS_PIPELINE = None
_EMPATHY_PIPELINE = None

_ZERO_SHOT_LOCK = threading.Lock()
_POLITENESS_LOCK = threading.Lock()
_EMPATHY_LOCK = threading.Lock()

logger = logging.getLogger("qa_engine")


def _load_zero_shot_pipeline():
    global _ZERO_SHOT_PIPELINE
    if _ZERO_SHOT_PIPELINE is not None:
        return _ZERO_SHOT_PIPELINE
    with _ZERO_SHOT_LOCK:
        if _ZERO_SHOT_PIPELINE is not None:
            return _ZERO_SHOT_PIPELINE
        try:
            from transformers import pipeline  # type: ignore
            t0 = time.perf_counter()
            _ZERO_SHOT_PIPELINE = pipeline(
                "zero-shot-classification",
                model="joeddav/xlm-roberta-large-xnli",
            )
            logger.info("qa.pipeline.loaded name=zero_shot model=joeddav/xlm-roberta-large-xnli load_ms=%.1f", (time.perf_counter() - t0) * 1000)
        except Exception as e:
            logger.warning("qa.pipeline.unavailable name=zero_shot err=%s", str(e))
            # Fallback: outro modelo multilingual de NLI
            try:
                from transformers import pipeline  # type: ignore
                t1 = time.perf_counter()
                _ZERO_SHOT_PIPELINE = pipeline(
                    "zero-shot-classification",
                    model="MoritzLaurer/mDeBERTa-v3-base-mnli-xnli",
                )
                logger.info("qa.pipeline.loaded name=zero_shot_fallback model=MoritzLaurer/mDeBERTa-v3-base-mnli-xnli load_ms=%.1f", (time.perf_counter() - t1) * 1000)
            except Exception as e2:
                logger.warning("qa.pipeline.unavailable name=zero_shot_fallback err=%s", str(e2))
                _ZERO_SHOT_PIPELINE = None
    return _ZERO_SHOT_PIPELINE


def _load_politeness_pipeline():
    global _POLITENESS_PIPELINE
    if _POLITENESS_PIPELINE is not None:
        return _POLITENESS_PIPELINE
    with _POLITENESS_LOCK:
        if _POLITENESS_PIPELINE is not None:
            return _POLITENESS_PIPELINE
        try:
            from transformers import pipeline  # type: ignore
            t0 = time.perf_counter()
            _POLITENESS_PIPELINE = pipeline(
                "text-classification",
                model="NOVA-vision-language/polite_bert",
            )
            logger.info("qa.pipeline.loaded name=politeness model=NOVA-vision-language/polite_bert load_ms=%.1f", (time.perf_counter() - t0) * 1000)
        except Exception as e:
            logger.warning("qa.pipeline.unavailable name=politeness err=%s", str(e))
            # Fallback: sentimento multilíngue como proxy de polidez
            try:
                from transformers import pipeline  # type: ignore
                t1 = time.perf_counter()
                sentiment = pipeline(
                    "sentiment-analysis",
                    model="nlptown/bert-base-multilingual-uncased-sentiment",
                )
                def _sentiment_as_politeness(text: str):
                    out = sentiment(text)
                    if isinstance(out, list) and out:
                        label = str(out[0].get("label", "")).lower()
                        score = float(out[0].get("score", 0.0))
                        try:
                            stars = int(label.split()[0])
                        except Exception:
                            stars = 3
                        polite = stars >= 4
                        mapped = {"label": "polite" if polite else "impolite", "score": score}
                        return [mapped]
                    return [{"label": "impolite", "score": 0.0}]
                _POLITENESS_PIPELINE = _sentiment_as_politeness
                logger.info("qa.pipeline.loaded name=politeness_fallback model=nlptown/bert-base-multilingual-uncased-sentiment load_ms=%.1f", (time.perf_counter() - t1) * 1000)
            except Exception as e2:
                logger.warning("qa.pipeline.unavailable name=politeness_fallback err=%s", str(e2))
                _POLITENESS_PIPELINE = None
    return _POLITENESS_PIPELINE


def _load_empathy_pipeline():
    global _EMPATHY_PIPELINE
    if _EMPATHY_PIPELINE is not None:
        return _EMPATHY_PIPELINE
    with _EMPATHY_LOCK:
        if _EMPATHY_PIPELINE is not None:
            return _EMPATHY_PIPELINE
        try:
            from transformers import pipeline  # type: ignore
            t0 = time.perf_counter()
            emotion = pipeline(
                "text-classification",
                model="cardiffnlp/twitter-xlm-roberta-base-emotion",
                top_k=None,
            )
            positive_aliases = {"joy", "love"}
            def _emotion_as_empathy(text: str):
                out = emotion(text)
                if isinstance(out, list) and out:
                    item = out[0]
                    if isinstance(item, list) and item:
                        item = max(item, key=lambda d: float(d.get("score", 0.0)))
                    label = str(item.get("label", "")).lower()
                    score = float(item.get("score", 0.0))
                    mapped = {"label": "empathetic" if label in positive_aliases else "not_empathetic", "score": score}
                    return [mapped]
                return [{"label": "not_empathetic", "score": 0.0}]
            _EMPATHY_PIPELINE = _emotion_as_empathy
            logger.info("qa.pipeline.loaded name=empathy model=cardiffnlp/twitter-xlm-roberta-base-emotion load_ms=%.1f", (time.perf_counter() - t0) * 1000)
        except Exception as e:
            logger.warning("qa.pipeline.unavailable name=empathy err=%s", str(e))
            # Fallback: modelo de emoção em inglês como proxy
            try:
                from transformers import pipeline  # type: ignore
                t1 = time.perf_counter()
                emotion = pipeline(
                    "text-classification",
                    model="bhadresh-savani/distilbert-base-uncased-emotion",
                    top_k=None,
                )
                positive_aliases = {"joy", "love"}
                def _emotion_as_empathy_en(text: str):
                    out = emotion(text)
                    if isinstance(out, list) and out:
                        item = out[0]
                        if isinstance(item, list) and item:
                            item = max(item, key=lambda d: float(d.get("score", 0.0)))
                        label = str(item.get("label", "")).lower()
                        score = float(item.get("score", 0.0))
                        mapped = {"label": "empathetic" if label in positive_aliases else "not_empathetic", "score": score}
                        return [mapped]
                    return [{"label": "not_empathetic", "score": 0.0}]
                _EMPATHY_PIPELINE = _emotion_as_empathy_en
                logger.info("qa.pipeline.loaded name=empathy_fallback model=bhadresh-savani/distilbert-base-uncased-emotion load_ms=%.1f", (time.perf_counter() - t1) * 1000)
            except Exception as e2:
                logger.warning("qa.pipeline.unavailable name=empathy_fallback err=%s", str(e2))
                _EMPATHY_PIPELINE = None
    return _EMPATHY_PIPELINE


def _zero_shot_any(texts: List[str], candidate_labels: List[str], threshold: float = 0.6) -> Optional[Tuple[str, float]]:
    """Run zero-shot over concatenated texts; return best (label, score) if above threshold."""
    if not texts:
        return None
    z = _load_zero_shot_pipeline()
    if z is None:
        return None
    try:
        joined = " \n".join(texts)[:3000]
        t0 = time.perf_counter()
        res = z(joined, candidate_labels=candidate_labels, multi_label=True)
        logger.debug("qa.zero_shot.infer duration_ms=%.1f labels=%d", (time.perf_counter() - t0) * 1000, len(candidate_labels))
        # HF returns dict with labels/scores arrays
        labels = res.get("labels", [])
        scores = res.get("scores", [])
        if not labels or not scores:
            return None
        best_idx = max(range(len(scores)), key=lambda i: scores[i])
        best_label = labels[best_idx]
        best_score = float(scores[best_idx])
        if best_score >= threshold:
            return best_label, best_score
    except Exception:
        return None
    return None


class CriterioVerifier:
    def __init__(self, criterio_id: str, descricao: str) -> None:
        self.criterio_id = criterio_id
        self.descricao = descricao

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:  # pragma: no cover - meant to be overridden
        raise NotImplementedError

    def _get_falas_atendente(self, transcricao: TranscricaoInput) -> List[Tuple[int, str]]:
        falas: List[Tuple[int, str]] = []
        for idx, seg in enumerate(transcricao.transcript):
            if seg.atendente:
                falas.append((idx, seg.segment))
        return falas


# ===== Grupo 1: Abertura e Procedimento =====

## FEZ SAUDAÇÃO?
class CriterioSaudacaoInicial(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("1.1.1", "Saudação Inicial")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        falas = [s.segment for s in transcricao.transcript if s.atendente]
        if not falas:
            return ResultadoCriterio(criterio_id=self.criterio_id, descricao=self.descricao, status="Não Aplicável", justificativa="Não há falas do atendente.")
        primeira = _normalize_text(falas[0])
        ok = any(x in primeira for x in ["bom dia", "boa tarde", "boa noite", "ola", "olá", "oi", "tudo bem", "tudo certo", "tudo bem?", "tudo certo?", "beleza", "beleza?"])
        return ResultadoCriterio(
            criterio_id=self.criterio_id,
            descricao=self.descricao,
            status="Atendido" if ok else "Não Atendido",
            justificativa="Saudação identificada no primeiro segmento." if ok else "Sem saudação no primeiro segmento."
        )

## MENCIONOU COMGAS?  
class CriterioAberturaContatoComgas(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("1.1.3", "Abertura Contato Comgás")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        falas = self._get_falas_atendente(transcricao)
        primeiros = [f for _, f in falas[:3]]
        joined = " ".join(primeiros)
        norm = _normalize_text(joined)
        ok = any(k in norm for k in ["comgas", "congas", "comgás", "congás", "com gas", "com  gás"]) and len(primeiros) > 0
        status = "Atendido" if ok else "Não Atendido"
        justificativa = (
            "Palavra-chave encontrada na abertura." if ok else "Não menciona Comgás nas primeiras falas."
        )
        return ResultadoCriterio(criterio_id=self.criterio_id, descricao=self.descricao, status=status, justificativa=justificativa)

## VERIFICOU SEGMENTO?
# TODO: REVER ESSE CRITERIO
class CriterioVerificouSegmento(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("1.1.4", "Verificou o Segmento")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        falas_atendente = self._get_falas_atendente(transcricao)
        if not falas_atendente:
            return ResultadoCriterio(criterio_id=self.criterio_id, descricao=self.descricao, status="Não Aplicável", justificativa="Não há falas do atendente.")
        primeiros = [f for _, f in falas_atendente[:6]]
        termos = [
            "segmento", "tipo de cliente", "qual o segmento", "qual seu segmento",
            "pf", "pessoa fisica", "pj", "pessoa juridica",
            "residencial", "comercial", "industrial", "categoria do cliente",
        ]
        joined = _normalize_text(" ".join(primeiros))
        if any(t in joined for t in termos):
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Atendido",
                justificativa="Verificação de segmento/tipo de cliente identificada nas primeiras falas."
            )
        return ResultadoCriterio(
            criterio_id=self.criterio_id,
            descricao=self.descricao,
            status="Não Atendido",
            justificativa="Sem verificação de segmento/tipo de cliente na abertura."
        )

## SOLICITOU CPF?
class CriterioSolicitouCPF(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("1.1.5", "Autenticação de Segurança (CPF)")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        for i, seg in enumerate(transcricao.transcript):
            if seg.atendente:
                norm = _normalize_text(seg.segment)
                if "cpf" in norm or "documento" in norm:
                    if i + 1 < len(transcricao.transcript) and not transcricao.transcript[i + 1].atendente:
                        return ResultadoCriterio(criterio_id=self.criterio_id, descricao=self.descricao, status="Atendido", justificativa="Agente solicitou CPF e cliente respondeu em seguida.")
                    return ResultadoCriterio(criterio_id=self.criterio_id, descricao=self.descricao, status="Não Atendido", justificativa="Agente solicitou CPF, mas sem resposta imediata do cliente.")
        return ResultadoCriterio(criterio_id=self.criterio_id, descricao=self.descricao, status="Não Atendido", justificativa="Não houve solicitação de CPF/documento.")

## SOLICITOU NOME?
class CriterioSolicitouNome(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("1.1.6", "Autenticação de Segurança (Nome)")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        termos = ["seu nome"]
        for _, fala in self._get_falas_atendente(transcricao):
            n = _normalize_text(fala)
            if any(t in n for t in termos):
                return ResultadoCriterio(criterio_id=self.criterio_id, descricao=self.descricao, status="Atendido", justificativa="Solicitação de nome completo identificada.")
        return ResultadoCriterio(criterio_id=self.criterio_id, descricao=self.descricao, status="Não Atendido", justificativa="Sem solicitação de nome completo.")

## INFORMOU PROTOCOLO?
class CriterioInformouProtocolo(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("3.2.1", "Informou Protocolo")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        regex = re.compile(r"protocolo[^a-z0-9]*([a-z0-9]{5,})", re.IGNORECASE)
        for _, fala in self._get_falas_atendente(transcricao):
            if "protocolo" in _normalize_text(fala):
                m = regex.search(_normalize_text(fala))
                if m:
                    return ResultadoCriterio(criterio_id=self.criterio_id, descricao=self.descricao, status="Atendido", justificativa=f"Protocolo identificado: {m.group(1)}")
                return ResultadoCriterio(criterio_id=self.criterio_id, descricao=self.descricao, status="Não Atendido", justificativa="Menciona protocolo, porém sem identificador válido.")
        return ResultadoCriterio(criterio_id=self.criterio_id, descricao=self.descricao, status="Não Atendido", justificativa="Nenhuma menção a protocolo.")

## REGISTROU SOLICITAÇÃO?
# TODO: REVER ESSE CRITERIO
class CriterioRegistrouSolicitacao(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("3.1.2", "Registrou Solicitação Sistema")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        frases = [
            "registrei no sistema", "registrado", "registro efetuado", "registro concluido", "registro realizado",
            "anotado no sistema", "anotei no sistema", "lancado no sistema", "lançado no sistema",
            "abrir o chamado", "abrindo o chamado", "abri o chamado", "chamado aberto", "ticket aberto", "ticket gerado",
            "gerar a solicitacao", "gerar a solicitação", "solicitacao gerada", "solicitação gerada",
            "registrar a solicitacao", "registrar a solicitação", "protocolei", "protocolo gerado", "criei a solicitacao",
            "vou abrir a solicitacao", "vou abrir a solicitação", "vou registrar", "vou protocolar",
        ]
        for _, fala in self._get_falas_atendente(transcricao):
            n = _normalize_text(fala)
            if any(p in n for p in frases):
                return ResultadoCriterio(criterio_id=self.criterio_id, descricao=self.descricao, status="Atendido", justificativa="Registro em sistema mencionado.")
        return ResultadoCriterio(criterio_id=self.criterio_id, descricao=self.descricao, status="Não Atendido", justificativa="Sem menção a registro de solicitação/chamado.")

## INFORMOU PRAZO?
class CriterioInformouPrazo(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("3.2.3", "Informou Prazo")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        padroes = [
            r"\bem ate\s+\d+\s+(dias?|horas?)\b",
            r"\bhoras? para resolver\b",
            r"\bate\s+o\s+final\s+do\s+dia\b",
            r"\bprazo\b",
        ]
        for _, fala in self._get_falas_atendente(transcricao):
            n = _normalize_text(fala)
            for p in padroes:
                if re.search(p, n):
                    return ResultadoCriterio(criterio_id=self.criterio_id, descricao=self.descricao, status="Atendido", justificativa="Prazo informado ao cliente.")
        return ResultadoCriterio(criterio_id=self.criterio_id, descricao=self.descricao, status="Não Atendido", justificativa="Nenhum prazo informado.")

# TODO: REVER ESSE CRITERIO, COLOCAR BERT/TRANSFORMERS
## VERIFICOU DÚVIDA ADICIONAL?
class CriterioVerificouDuvidaAdicional(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("4.1.1", "Verificação de Dúvida Adicional")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        falas = self._get_falas_atendente(transcricao)
        ultimas = [f for _, f in falas[-8:]]
        n = _normalize_text(" ".join(ultimas))
        frases = [
            "posso ajudar em algo mais", "posso ajudar com algo mais", "posso ajudar em mais alguma coisa",
            "restou alguma duvida", "ficou alguma duvida", "tem mais alguma duvida",
            "mais alguma solicitacao", "mais alguma solicitação", "mais alguma coisa", "algo mais",
        ]
        ok = (any(fr in n for fr in frases) or n.endswith("?")) and len(ultimas) > 0
        return ResultadoCriterio(
            criterio_id=self.criterio_id,
            descricao=self.descricao,
            status="Atendido" if ok else "Não Atendido",
            justificativa="Checagem de dúvida adicional identificada no encerramento." if ok else "Sem verificação de dúvida adicional."
        )

## ENCERRAMENTO PADRÃO?
class CriterioEncerramentoPadrao(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("4.1.2", "Encerramento Padrão")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        falas = self._get_falas_atendente(transcricao)
        ultimas = [f for _, f in falas[-3:]]
        n = _normalize_text(" ".join(ultimas))
        frases = [
            "a comgas agradece",
            "a com gas agradece",
            "tenha um bom dia",
            "tenha uma boa tarde",
            "tenha uma boa noite",
            "tenha um bom resto do dia",
            "tenha uma bom resto de dia",
        ]
        ok = any(fr in n for fr in frases) and len(ultimas) > 0
        return ResultadoCriterio(
            criterio_id=self.criterio_id,
            descricao=self.descricao,
            status="Atendido" if ok else "Não Atendido",
            justificativa="Frase de encerramento identificada." if ok else "Sem encerramento padrão nas últimas falas."
        )


# ===== Grupo 2: Comunicação e Soft Skills =====

# TODO: REVER ESSE CRITERIO, COLOCAR NOVA-vision-language/polite_bert
## CORDEALIDADE?
class CriterioCordialidade(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("1.2.1", "Cordialidade")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        # 1) Tentar classificador de polidez, se disponível
        politeness = _load_politeness_pipeline()
        if politeness is not None:
            try:
                texto_agente_full = " \n".join(s.segment for s in transcricao.transcript if s.atendente)[:3000]
                if texto_agente_full:
                    resp = politeness(texto_agente_full)
                    if isinstance(resp, list) and resp:
                        label = str(resp[0].get("label", "")).lower()
                        score = float(resp[0].get("score", 0.0))
                        if ("polite" in label or "cordial" in label) and score >= 0.6:
                            return ResultadoCriterio(criterio_id=self.criterio_id, descricao=self.descricao, status="Atendido", justificativa=f"Modelo de polidez indicou cordialidade (score {score:.2f}).")
                        if ("impolite" in label or "rude" in label or "nao_educado" in label) and score >= 0.6:
                            return ResultadoCriterio(criterio_id=self.criterio_id, descricao=self.descricao, status="Não Atendido", justificativa=f"Modelo de polidez indicou falta de cordialidade (score {score:.2f}).")
            except Exception:
                pass
        # 2) Fallback heurístico
        palavras_positivas = [
            "por favor", "por gentileza", "obrigado", "obrigada", "muito obrigado", "muito obrigada",
            "agradeco", "agradeço", "gentileza", "gentilmente", "desculpa", "desculpe", "perdao", "perdão",
            "fico a disposicao", "fico a sua disposicao", "fico à disposição", "fico a disposição",
            "bom dia", "boa tarde", "boa noite", "tenha um bom dia", "tenha uma boa tarde", "tenha uma boa noite",
        ]
        palavras_negativas = [
            "porra", "caralho", "merda", "puta", "vtnc", "desgraca", "desgraça", "fdp", "idiota", "burro", "imbecil",
        ]
        texto_agente = _normalize_text(" ".join(s.segment for s in transcricao.transcript if s.atendente))
        pos = sum(1 for w in palavras_positivas if w in texto_agente)
        neg = sum(1 for w in palavras_negativas if w in texto_agente)
        if neg > 0:
            return ResultadoCriterio(criterio_id=self.criterio_id, descricao=self.descricao, status="Não Atendido", justificativa="Uso de termos agressivos pelo atendente.")
        if pos >= 1:
            return ResultadoCriterio(criterio_id=self.criterio_id, descricao=self.descricao, status="Atendido", justificativa="Expressões de cordialidade identificadas.")
        return ResultadoCriterio(criterio_id=self.criterio_id, descricao=self.descricao, status="Não Atendido", justificativa="Não há marcas claras de cordialidade.")

# TODO: REVER ESSE CRITERIO
# from transformers import pipeline

# # Carrega o pipeline de classificação de texto com o modelo de empatia
# classifier = pipeline("text-classification", model="yiting-li/empathy-selection")

# # Textos para análise
# textos_empaticos = [
#     "Sinto muito que isso tenha acontecido com você.",
#     "Eu entendo perfeitamente o que você está sentindo.",
#     "Isso deve ser muito difícil para você."
# ]

# textos_nao_empaticos = [
#     "Apenas supere isso.",
#     "Isso não é um grande problema.",
#     "Eu não tenho tempo para isso agora."
# ]

# # Realiza a classificação para cada texto e exibe os resultados
# print("Resultados para frases empáticas:")
# for texto in textos_empaticos:
#     resultado = classifier(texto)
#     print(f"Texto: '{texto}'")
#     print(f"  - Classificação: {resultado[0]['label']} (Confiança: {resultado[0]['score']:.4f})\n")

# print("\nResultados para frases não empáticas:")
# for texto in textos_nao_empaticos:
#     resultado = classifier(texto)
#     print(f"Texto: '{texto}'")
#     print(f"  - Classificação: {resultado[0]['label']} (Confiança: {resultado[0]['score']:.4f})\n")

## EMPATIA?
class CriterioEmpatia(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("2.2.1", "Demonstrou Empatia")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        # 1) Se disponível, usar classificador de empatia nas respostas do atendente após queixa
        empathy = _load_empathy_pipeline()
        if empathy is not None:
            try:
                for i, seg in enumerate(transcricao.transcript):
                    if not seg.atendente:
                        n_cli = _normalize_text(seg.segment)
                        negativa = any(o in n_cli for o in ["horrivel", "péssimo", "absurdo", "demora", "nunca atendem", "puta", "merda"]) or (seg.delta_pitch is not None and seg.delta_pitch >= 4.0)
                        if not negativa:
                            continue
                        agent_seen = 0
                        for j in range(i + 1, min(i + 7, len(transcricao.transcript))):
                            if transcricao.transcript[j].atendente:
                                agent_seen += 1
                                resposta = transcricao.transcript[j].segment
                                out = empathy(resposta)
                                if isinstance(out, list) and out:
                                    label = str(out[0].get("label", "")).lower()
                                    score = float(out[0].get("score", 0.0))
                                    if ("empathy" in label or "empathetic" in label or "empatia" in label) and score >= 0.6:
                                        return ResultadoCriterio(criterio_id=self.criterio_id, descricao=self.descricao, status="Atendido", justificativa=f"Modelo de empatia indicou resposta empática (score {score:.2f}).")
                                if agent_seen >= 2:
                                    break
            except Exception:
                pass
        # 2) Fallback heurístico
        frases_empaticas = [
            "sinto muito", "lamento", "entendo", "compreendo", "peço desculpas", "desculpa", "desculpe",
            "entendo sua frustraçao", "entendo sua frustração",
        ]
        ofensas_cliente = ["horrivel", "péssimo", "absurdo", "demora", "nunca atendem", "puta", "merda"]
        # Regra: após fala negativa do cliente, o atendente deve responder com frase empática nas próximas 2 falas do atendente
        for i, seg in enumerate(transcricao.transcript):
            if not seg.atendente:
                n_cli = _normalize_text(seg.segment)
                negativa = any(o in n_cli for o in ofensas_cliente) or (seg.delta_pitch is not None and seg.delta_pitch >= 4.0)
                if not negativa:
                    continue
                agent_seen = 0
                for j in range(i + 1, min(i + 7, len(transcricao.transcript))):
                    if transcricao.transcript[j].atendente:
                        agent_seen += 1
                        n_ag = _normalize_text(transcricao.transcript[j].segment)
                        if any(e in n_ag for e in frases_empaticas):
                            return ResultadoCriterio(criterio_id=self.criterio_id, descricao=self.descricao, status="Atendido", justificativa="Resposta empática após queixa do cliente.")
                        if agent_seen >= 2:
                            break
        return ResultadoCriterio(criterio_id=self.criterio_id, descricao=self.descricao, status="Não Atendido", justificativa="Não foram encontradas respostas empáticas após queixa do cliente.")

# TODO: REVER ESSE CRITERIO
# import textstat
#
# # Texto para análise
# texto_claro = "A pesquisa mostrou que as pessoas preferem mensagens diretas e fáceis de entender. A comunicação simples é mais eficaz."
#
# texto_complexo = "O estudo, que envolveu uma amostra representativa de 1.500 participantes, elucidou que a predileção por uma sintaxe simplificada e vocabulário acessível está correlacionada com uma maior taxa de retenção informacional e engajamento cognitivo por parte dos interlocutores."
#
# # Análise do texto claro
# print("Análise do texto claro:")
# print(f"  - Nível de Leitura (Flesch-Kincaid): {textstat.flesch_kincaid_grade(texto_claro)}")
# print(f"  - Facilidade de Leitura (Flesch Reading Ease): {textstat.flesch_reading_ease(texto_claro)}")
# print(f"  - Índice Gunning Fog: {textstat.gunning_fog(texto_claro)}")
#
# print("\n" + "="*50 + "\n")
#
# # Análise do texto complexo
# print("Análise do texto complexo:")
# print(f"  - Nível de Leitura (Flesch-Kincaid): {textstat.flesch_kincaid_grade(texto_complexo)}")
# print(f"  - Facilidade de Leitura (Flesch Reading Ease): {textstat.flesch_reading_ease(texto_complexo)}")
# print(f"  - Índice Gunning Fog: {textstat.gunning_fog(texto_complexo)}")


## CLARIDADE?
class CriterioClareza(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("2.2.2", "Clareza")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        # Heurística: sentenças curtas e poucos vícios => claro
        agent_segments = [s.segment for s in transcricao.transcript if s.atendente]
        if not agent_segments:
            return ResultadoCriterio(criterio_id=self.criterio_id, descricao=self.descricao, status="Não Aplicável", justificativa="Não há falas do atendente.")
        sentences = []
        for seg in agent_segments:
            sentences.extend(re.split(r"[\.!?]+", seg))
        sentences = [s.strip() for s in sentences if s.strip()]
        if not sentences:
            return ResultadoCriterio(criterio_id=self.criterio_id, descricao=self.descricao, status="Não Atendido", justificativa="Falas do atendente sem sentenças válidas.")
        avg_len = sum(len(s.split()) for s in sentences) / max(1, len(sentences))
        vicios = ["tipo assim", "ne", "né", "ta", "tá", "ok?", "beleza?", "certo?", "hum", "ahn"]
        agent_text = _normalize_text(" ".join(agent_segments))
        vicio_count = sum(agent_text.count(_normalize_text(v)) for v in vicios)
        if avg_len <= 22 and vicio_count <= 3:
            return ResultadoCriterio(criterio_id=self.criterio_id, descricao=self.descricao, status="Atendido", justificativa=f"Sentenças curtas (média {avg_len:.1f}) e poucos vícios ({vicio_count}).")
        return ResultadoCriterio(criterio_id=self.criterio_id, descricao=self.descricao, status="Não Atendido", justificativa=f"Sentenças longas (média {avg_len:.1f}) ou muitos vícios ({vicio_count}).")

## ARGUMENTAÇÃO?
class CriterioArgumentacao(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("2.2.3", "Argumentação")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        conectivos = ["porque", "pois", "portanto", "assim", "devido", "por conta", "em razao", "em razão", "logo"]
        for _, fala in self._get_falas_atendente(transcricao):
            n = _normalize_text(fala)
            if any(c in n for c in conectivos):
                return ResultadoCriterio(criterio_id=self.criterio_id, descricao=self.descricao, status="Atendido", justificativa="Conectivos de explicação/causa identificados.")
        return ResultadoCriterio(criterio_id=self.criterio_id, descricao=self.descricao, status="Não Atendido", justificativa="Sem marcas de argumentação clara.")

## USOU GERUNDIO?   
class CriterioUsoGerundio(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("1.2.2", "Usou Gerúndio?")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        pattern = re.compile(r"\b\w+(ando|endo|indo)\b", re.IGNORECASE)
        for _, fala in self._get_falas_atendente(transcricao):
            if pattern.search(fala):
                return ResultadoCriterio(criterio_id=self.criterio_id, descricao=self.descricao, status="Não Atendido", justificativa="Uso de gerúndio identificado.")
        return ResultadoCriterio(criterio_id=self.criterio_id, descricao=self.descricao, status="Atendido", justificativa="Sem gerúndio nas falas do atendente.")

# TODO: REVER ESSE CRITERIO, COLOCAR ALGO DE ACORDO COM O TAMANHO DA TRANSCRIÇÃO
## VÍCIOS DE LINGUAGEM?
class CriterioViciosLinguagem(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("1.2.3", "Vícios de Linguagem")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        vicios = ["tipo assim", "ne", "né", "ta", "tá", "ok?", "beleza?", "certo?", "hum", "ahn", "entao", "então"]
        texto = _normalize_text(" ".join([s.segment for s in transcricao.transcript if s.atendente]))
        palavras_agente = len(texto.split())
        total = 0
        for v in vicios:
            total += texto.count(_normalize_text(v))
        limite = max(5, int(palavras_agente / 200) + 3)
        if total > limite:
            return ResultadoCriterio(criterio_id=self.criterio_id, descricao=self.descricao, status="Não Atendido", justificativa=f"{total} ocorrências de vícios de linguagem (limite {limite}).")
        return ResultadoCriterio(criterio_id=self.criterio_id, descricao=self.descricao, status="Atendido", justificativa=f"{total} ocorrências de vícios de linguagem (limite {limite}).")

## ESCUTA ATIVA?
class CriterioEscutaAtiva(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("1.2.4", "Escuta Ativa")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        confirmacoes = ["entendi", "certo", "compreendo", "deixa eu ver se entendi", "ok, entendi"]
        for i, seg in enumerate(transcricao.transcript):
            if not seg.atendente:
                if len(seg.segment.split()) >= 12:
                    # procurar próxima fala do atendente
                    for j in range(i + 1, min(i + 5, len(transcricao.transcript))):
                        if transcricao.transcript[j].atendente:
                            n = _normalize_text(transcricao.transcript[j].segment)
                            if any(c in n for c in confirmacoes):
                                return ResultadoCriterio(criterio_id=self.criterio_id, descricao=self.descricao, status="Atendido", justificativa="Confirmação após fala longa do cliente.")
                            break
        return ResultadoCriterio(criterio_id=self.criterio_id, descricao=self.descricao, status="Não Atendido", justificativa="Sem confirmação após fala longa do cliente.")


# ===== Grupo 3: Critérios Específicos de Negócio =====

## INCENTIVOU CANAIS DIGITAIS?
class CriterioIncentivouCanaisDigitais(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("D01", "Incentivo ao Uso de Canais Digitais")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        termos = ["aplicativo", "app", "site", "portal comgas", "portal com gas", "portal comgás", "portal com gás", "canais digitais", "agencia virtual", "agência virtual", "comgas virtual", "comgás virtual", "com gas virtual", "com gás virtual"]
        for _, fala in self._get_falas_atendente(transcricao):
            n = _normalize_text(fala)
            if any(t in n for t in termos):
                return ResultadoCriterio(criterio_id=self.criterio_id, descricao=self.descricao, status="Atendido", justificativa="Canais digitais mencionados.")
        return ResultadoCriterio(criterio_id=self.criterio_id, descricao=self.descricao, status="Não Atendido", justificativa="Sem menção a canais digitais.")

# TODO: REVER ESSE CRITERIO, COLOCAR BERT
## SONDOU NOTA BAIXA?
class CriterioSondouNotaBaixa(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("CX01", "Sondou Motivo da Nota Baixa (NPS)")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        # Tentar zero-shot para detectar sondagem se disponível
        falas_agente = [s.segment for s in transcricao.transcript if s.atendente]
        z = _load_zero_shot_pipeline()
        if z is not None:
            try:
                best = _zero_shot_any(falas_agente[-8:], ["sondar motivo da nota", "perguntar razoes", "investigar motivo do nps"], threshold=0.7)
                if best is not None and best[1] >= 0.7:
                    return ResultadoCriterio(criterio_id=self.criterio_id, descricao=self.descricao, status="Atendido", justificativa=f"Zero-shot indicou sondagem de motivo (score {best[1]:.2f}).")
            except Exception:
                pass
        # Fallback: heurística
        mencao_nota_idxs: List[int] = []
        padrao_nota = re.compile(r"\b(dei\s*nota\s*(0|1|2)|nota\s*(0|1|2)|nota\s*baixa|dei\s*(zero|um|dois))\b")
        for i, seg in enumerate(transcricao.transcript):
            if not seg.atendente:
                n = _normalize_text(seg.segment)
                if padrao_nota.search(n) or any(t in n for t in ["nps", "pesquisa de satisfacao", "pesquisa de satisfação", "avaliacao", "avaliação"]):
                    mencao_nota_idxs.append(i)
        perguntas = [
            "por que", "porque", "motivo", "o que aconteceu", "poderia me contar", "pode me contar",
            "o que te levou", "qual foi o motivo", "poderia explicar", "pode explicar", "pode detalhar",
        ]
        for idx in mencao_nota_idxs:
            for j in range(idx + 1, min(idx + 6, len(transcricao.transcript))):
                seg = transcricao.transcript[j]
                if seg.atendente:
                    n = _normalize_text(seg.segment)
                    if any(p in n for p in perguntas) or n.endswith("?"):
                        return ResultadoCriterio(criterio_id=self.criterio_id, descricao=self.descricao, status="Atendido", justificativa="Sondagem após menção de nota baixa.")
                    break
        if mencao_nota_idxs:
            return ResultadoCriterio(criterio_id=self.criterio_id, descricao=self.descricao, status="Não Atendido", justificativa="Sem sondagem após menção de nota baixa.")
        return ResultadoCriterio(criterio_id=self.criterio_id, descricao=self.descricao, status="Não Aplicável", justificativa="Não há menção a nota na chamada.")

## CONFIRMANDO ENDEREÇO DE EMERGÊNCIA?
class CriterioConfirmouEnderecoEmergencia(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("T03", "Emergência: Confirmou Endereço")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        termos = ["endereco", "endereço", "rua", "numero", "número", "ponto de referencia", "ponto de referência", "proximo a", "próximo a"]
        for _, fala in self._get_falas_atendente(transcricao):
            n = _normalize_text(fala)
            if any(t in n for t in termos):
                return ResultadoCriterio(criterio_id=self.criterio_id, descricao=self.descricao, status="Atendido", justificativa="Coleta/validação de endereço identificada.")
        return ResultadoCriterio(criterio_id=self.criterio_id, descricao=self.descricao, status="Não Atendido", justificativa="Sem confirmação de endereço/ponto de referência.")

## CONFIRMANDO DADOS DA FATURA?
class CriterioConfirmouDadosFatura(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("F01", "Confirmação de Dados da Fatura")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        termos = ["valor da fatura", "vencimento", "mes de referencia", "mês de referência"]
        for _, fala in self._get_falas_atendente(transcricao):
            n = _normalize_text(fala)
            if any(t in n for t in termos):
                return ResultadoCriterio(criterio_id=self.criterio_id, descricao=self.descricao, status="Atendido", justificativa="Dados de fatura confirmados.")
        return ResultadoCriterio(criterio_id=self.criterio_id, descricao=self.descricao, status="Não Atendido", justificativa="Sem confirmação de dados de fatura.")

# TODO: REVER ESSE CRITERIO, COLOCAR BERT
## OFERECENDO SEGUNDA VIA?
class CriterioOfereceuSegundaVia(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("F02", "Ofereceu Segunda Via")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        # Zero-shot opcional
        z = _load_zero_shot_pipeline()
        if z is not None:
            try:
                best = _zero_shot_any([s.segment for s in transcricao.transcript if s.atendente][-8:], ["oferecer segunda via", "fornecer codigo de barras", "enviar boleto"], threshold=0.7)
                if best is not None and best[1] >= 0.7:
                    return ResultadoCriterio(criterio_id=self.criterio_id, descricao=self.descricao, status="Atendido", justificativa=f"Zero-shot indicou oferta de segunda via (score {best[1]:.2f}).")
            except Exception:
                pass
        termos = [
            "segunda via", "segunda via da fatura", "segunda via da conta", "via da fatura", "via do boleto",
            "codigo de barras", "código de barras", "linha digitavel", "linha digitável", "digitos", "dígitos",
            "boleto", "reenviar a fatura", "reenviar fatura", "enviar pdf", "enviar a fatura", "reenviar boleto",
        ]
        for _, fala in self._get_falas_atendente(transcricao):
            if any(t in _normalize_text(fala) for t in termos):
                return ResultadoCriterio(criterio_id=self.criterio_id, descricao=self.descricao, status="Atendido", justificativa="Segunda via ou códigos mencionados.")
        return ResultadoCriterio(criterio_id=self.criterio_id, descricao=self.descricao, status="Não Atendido", justificativa="Sem oferta de segunda via/código de barras.")

## EXPLICANDO COBRANÇA?
class CriterioExplicouCobranca(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("F03", "Explicou Detalhes da Cobrança")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        termos = ["taxa de servico", "taxa de serviço", "consumo", "impostos", "juros"]
        for _, fala in self._get_falas_atendente(transcricao):
            if any(t in _normalize_text(fala) for t in termos):
                return ResultadoCriterio(criterio_id=self.criterio_id, descricao=self.descricao, status="Atendido", justificativa="Detalhes de cobrança explicados.")
        return ResultadoCriterio(criterio_id=self.criterio_id, descricao=self.descricao, status="Não Atendido", justificativa="Sem explicação de detalhes da cobrança.")

# TODO: REVER ESSE CRITERIO, COLOCAR BERT
## CONTESTANDO FATURA?
class CriterioContestacaoFatura(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("F04", "Contestação de Fatura")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        # Zero-shot opcional para ações do agente
        z = _load_zero_shot_pipeline()
        if z is not None:
            try:
                best = _zero_shot_any([s.segment for s in transcricao.transcript if s.atendente], ["abrir contestacao", "registrar contestacao", "tratar cobranca indevida"], threshold=0.7)
                if best is not None and best[1] >= 0.7:
                    return ResultadoCriterio(criterio_id=self.criterio_id, descricao=self.descricao, status="Atendido", justificativa=f"Zero-shot indicou tratativa de contestação (score {best[1]:.2f}).")
            except Exception:
                pass
        termos_cliente = [
            "contestar", "contestacao", "contestação", "cobranca indevida", "cobrança indevida",
            "nao reconheco esse valor", "não reconheço esse valor", "valor indevido", "fatura errada", "valor errado",
        ]
        cliente_mencionou = any(any(t in _normalize_text(s.segment) for t in termos_cliente) for s in transcricao.transcript if not s.atendente)
        if not cliente_mencionou:
            return ResultadoCriterio(criterio_id=self.criterio_id, descricao=self.descricao, status="Não Aplicável", justificativa="Cliente não mencionou contestação.")
        termos_agente = [
            "registrar contestacao", "registrar contestação", "abrir contestacao", "abrir contestação", "abrir chamado",
            "encaminhar contestacao", "encaminhar contestação", "analisar a cobranca", "analisar a cobrança",
            "protocolo de contestacao", "protocolo de contestação", "abrir protocolo", "abrir solicitacao", "abrir solicitação",
        ]
        for _, fala in self._get_falas_atendente(transcricao):
            if any(t in _normalize_text(fala) for t in termos_agente):
                return ResultadoCriterio(criterio_id=self.criterio_id, descricao=self.descricao, status="Atendido", justificativa="Tratou a contestação da fatura.")
        return ResultadoCriterio(criterio_id=self.criterio_id, descricao=self.descricao, status="Não Atendido", justificativa="Sem tratativa para contestação de fatura.")

## VERIFICANDO PAGAMENTO?
class CriterioVerificouPagamento(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("F05", "Verificou Status de Pagamento")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        termos = ["consta como pago", "pagamento confirmado", "ainda em aberto", "em aberto", "pendente", "pago", "confirmado", "confirmar pagamento", "cancelar pagamento", "cancelada", "cancelado", "cancelar", "pagamento pendente", "pendente"]
        for _, fala in self._get_falas_atendente(transcricao):
            if any(t in _normalize_text(fala) for t in termos):
                return ResultadoCriterio(criterio_id=self.criterio_id, descricao=self.descricao, status="Atendido", justificativa="Status de pagamento verificado.")
        return ResultadoCriterio(criterio_id=self.criterio_id, descricao=self.descricao, status="Não Atendido", justificativa="Sem verificação de status de pagamento.")

## INFORMANDO RELAGAÇÃO?        
class CriterioInformouReligacao(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("F06", "Informou sobre Religação")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        termos = ["religacao", "religação", "restabelecer o servico", "restabelecer o serviço", "prazo para religar", "religar"]
        for _, fala in self._get_falas_atendente(transcricao):
            if any(t in _normalize_text(fala) for t in termos):
                return ResultadoCriterio(criterio_id=self.criterio_id, descricao=self.descricao, status="Atendido", justificativa="Orientações sobre religação fornecidas.")
        return ResultadoCriterio(criterio_id=self.criterio_id, descricao=self.descricao, status="Não Atendido", justificativa="Sem orientações sobre religação.")

## RENEGOCIAÇÃO DE DÍVIDA?
class CriterioRenegociacaoDivida(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("F07", "Renegociação de Dívida")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        termos = ["negociar", "parcelamento", "acordo", "renegociacao", "renegociação", "divida", "dívida"]
        for _, fala in self._get_falas_atendente(transcricao):
            if any(t in _normalize_text(fala) for t in termos):
                return ResultadoCriterio(criterio_id=self.criterio_id, descricao=self.descricao, status="Atendido", justificativa="Renegociação tratada.")
        return ResultadoCriterio(criterio_id=self.criterio_id, descricao=self.descricao, status="Não Atendido", justificativa="Sem tratativa de renegociação.")

## CADASTRO DE FATURA DIGITAL?
class CriterioCadastroFaturaDigital(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("F09", "Cadastro de Fatura Digital")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        termos = ["fatura por e-mail", "fatura digital", "enviar por email", "enviar por e-mail"]
        for _, fala in self._get_falas_atendente(transcricao):
            if any(t in _normalize_text(fala) for t in termos):
                return ResultadoCriterio(criterio_id=self.criterio_id, descricao=self.descricao, status="Atendido", justificativa="Cadastro/menção de fatura digital identificado.")
        return ResultadoCriterio(criterio_id=self.criterio_id, descricao=self.descricao, status="Não Atendido", justificativa="Sem fatura digital.")

# TODO: REVER ESSE CRITERIO, COLOCAR BERT
## ALTERAÇÃO DE DATA DE VENCIMENTO?
class CriterioAlterouVencimento(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("F10", "Alteração de Data de Vencimento")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        z = _load_zero_shot_pipeline()
        if z is not None:
            try:
                best = _zero_shot_any([s.segment for s in transcricao.transcript if s.atendente], ["alterar data de vencimento", "prorrogar vencimento", "adiantar vencimento"], threshold=0.7)
                if best is not None and best[1] >= 0.7:
                    return ResultadoCriterio(criterio_id=self.criterio_id, descricao=self.descricao, status="Atendido", justificativa=f"Zero-shot indicou orientação sobre vencimento (score {best[1]:.2f}).")
            except Exception:
                pass
        termos = [
            "alterar o vencimento", "mudar a data", "alterar data de vencimento", "alteracao de vencimento", "alteração de vencimento",
            "mudanca de vencimento", "mudança de vencimento", "trocar a data", "prorrogar o vencimento", "adiantar o vencimento",
            "postergar o vencimento", "nova data de vencimento",
        ]
        for _, fala in self._get_falas_atendente(transcricao):
            if any(t in _normalize_text(fala) for t in termos):
                return ResultadoCriterio(criterio_id=self.criterio_id, descricao=self.descricao, status="Atendido", justificativa="Informações sobre alteração de vencimento fornecidas.")
        return ResultadoCriterio(criterio_id=self.criterio_id, descricao=self.descricao, status="Não Atendido", justificativa="Sem orientação sobre alteração de vencimento.")

## INFORMOU ESTORNO?
class CriterioInformouEstorno(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("F11", "Reembolso/Estorno")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        termos = ["estorno", "reembolso", "credito na proxima fatura", "crédito na próxima fatura"]
        for _, fala in self._get_falas_atendente(transcricao):
            if any(t in _normalize_text(fala) for t in termos):
                return ResultadoCriterio(criterio_id=self.criterio_id, descricao=self.descricao, status="Atendido", justificativa="Orientação sobre estorno/reembolso informada.")
        return ResultadoCriterio(criterio_id=self.criterio_id, descricao=self.descricao, status="Não Atendido", justificativa="Sem informação de estorno/reembolso.")

## ANALISOU CONSUMO ELEVADO?
class CriterioAnalisouConsumo(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("F12", "Análise de Consumo Elevado")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        termos = ["consumo alto", "vazamento", "leitura do medidor", "consumo elevado", "gastando muito", "gastando gas", "gastando gás", "muito consumo"]
        for _, fala in self._get_falas_atendente(transcricao):
            if any(t in _normalize_text(fala) for t in termos):
                return ResultadoCriterio(criterio_id=self.criterio_id, descricao=self.descricao, status="Atendido", justificativa="Análise de consumo/possível vazamento tratada.")
        return ResultadoCriterio(criterio_id=self.criterio_id, descricao=self.descricao, status="Não Atendido", justificativa="Sem análise de consumo elevado.")

## NÃO RECEBEU FATURA?
class CriterioNaoRecebeuFatura(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("F13", "Não recebeu a fatura")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        cliente_disso = any("nao recebi" in _normalize_text(s.segment) and ("conta" in _normalize_text(s.segment) or "fatura" in _normalize_text(s.segment)) for s in transcricao.transcript if not s.atendente)
        if not cliente_disso:
            return ResultadoCriterio(criterio_id=self.criterio_id, descricao=self.descricao, status="Não Aplicável", justificativa="Cliente não mencionou falta de recebimento da fatura.")
        termos_agente = ["segunda via", "enviar por email", "enviar por e-mail", "codigo de barras", "código de barras", "nao recebi fatura", "nao recebi a fatura", "não recebi fatura", "não recebi a fatura"]
        for _, fala in self._get_falas_atendente(transcricao):
            if any(t in _normalize_text(fala) for t in termos_agente):
                return ResultadoCriterio(criterio_id=self.criterio_id, descricao=self.descricao, status="Atendido", justificativa="Agente ofereceu segunda via/alternativa.")
        return ResultadoCriterio(criterio_id=self.criterio_id, descricao=self.descricao, status="Não Atendido", justificativa="Sem oferta após relato de não recebimento.")

# TODO: REVER ESSE CRITERIO, COLOCAR APROXIMAÇÃO SEMANTICA
## PAGAMENTO EM DUPLICIDADE?
class CriterioPagamentoDuplicidade(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("F14", "Pagamento em Duplicidade")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        z = _load_zero_shot_pipeline()
        if z is not None:
            try:
                best = _zero_shot_any([s.segment for s in transcricao.transcript if s.atendente], ["tratar pagamento em duplicidade", "abrir estorno por duplicidade"], threshold=0.7)
                if best is not None and best[1] >= 0.7:
                    return ResultadoCriterio(criterio_id=self.criterio_id, descricao=self.descricao, status="Atendido", justificativa=f"Zero-shot indicou tratativa de duplicidade (score {best[1]:.2f}).")
            except Exception:
                pass
        termos_client = [
            "paguei duas vezes", "pagamento duplicado", "em duplicidade", "duas cobrancas", "duas cobranças",
            "paguei em dobro", "paguei duas contas", "pagamento repetido",
        ]
        cliente_mencionou = any(any(t in _normalize_text(s.segment) for t in termos_client) for s in transcricao.transcript if not s.atendente)
        if not cliente_mencionou:
            return ResultadoCriterio(criterio_id=self.criterio_id, descricao=self.descricao, status="Não Aplicável", justificativa="Sem menção a duplicidade pelo cliente.")
        termos_agente = [
            "abrir solicitacao de estorno", "abrir solicitação de estorno", "verificar duplicidade", "analisar pagamentos",
            "estorno", "solicitar reembolso", "devolver o valor", "lancar credito", "lançar crédito",
            "abrir protocolo de estorno", "comprovante dos dois pagamentos", "validar duplicidade",
        ]
        for _, fala in self._get_falas_atendente(transcricao):
            if any(t in _normalize_text(fala) for t in termos_agente):
                return ResultadoCriterio(criterio_id=self.criterio_id, descricao=self.descricao, status="Atendido", justificativa="Tratou duplicidade de pagamento.")
        return ResultadoCriterio(criterio_id=self.criterio_id, descricao=self.descricao, status="Não Atendido", justificativa="Sem tratativa de duplicidade.")

## INFORMOU SOBRE JUROS E MULTA?
class CriterioInformouJurosMulta(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("F15", "Informou sobre Juros e Multa")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        for _, fala in self._get_falas_atendente(transcricao):
            if any(t in _normalize_text(fala) for t in ["juros", "multa por atraso", "multa"]):
                return ResultadoCriterio(criterio_id=self.criterio_id, descricao=self.descricao, status="Atendido", justificativa="Informou juros/multa.")
        return ResultadoCriterio(criterio_id=self.criterio_id, descricao=self.descricao, status="Não Atendido", justificativa="Não informou juros/multa.")

## VERIFICOU DÉBITO AUTOMÁTICO?
class CriterioVerificouDebitoAutomatico(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("F08", "Verificou Débito Automático")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        termos = ["debito automatico", "débito automático", "debito em conta", "débito em conta"]
        for _, fala in self._get_falas_atendente(transcricao):
            n = _normalize_text(fala)
            if any(t in n for t in termos):
                return ResultadoCriterio(criterio_id=self.criterio_id, descricao=self.descricao, status="Atendido", justificativa="Debitado automático verificado/oferecido.")
        return ResultadoCriterio(criterio_id=self.criterio_id, descricao=self.descricao, status="Não Atendido", justificativa="Sem verificação de débito automático.")


# ===== Grupo 4: Critérios de Timing =====

## ATENDIMENTO EM ATÉ 5 SEGUNDOS?
class CriterioAtendimentoCincoSegundos(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("1.1.1", "Atendimento em até 5 segundos")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        falas_atendente = self._get_falas_atendente(transcricao)
        
        if not falas_atendente:
            return ResultadoCriterio(
                criterio_id=self.criterio_id, 
                descricao=self.descricao, 
                status="Não Aplicável", 
                justificativa="Não há falas do atendente na transcrição."
            )
        
        # Pegar a primeira fala do atendente
        primeira_fala_idx, primeira_fala_texto = falas_atendente[0]
        primeiro_segmento_atendente = transcricao.transcript[primeira_fala_idx]
        
        # Verificar se o atendente começou a falar em até 5 segundos
        tempo_inicio_atendente = primeiro_segmento_atendente.start_time
        
        if tempo_inicio_atendente <= 5.0:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Atendido",
                justificativa=f"Atendente iniciou o atendimento em {tempo_inicio_atendente:.1f} segundos."
            )
        else:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Atendido",
                justificativa=f"Atendente demorou {tempo_inicio_atendente:.1f} segundos para iniciar o atendimento (limite: 5s)."
            )

## RETORNOU A CADA 1 MINUTO?
class CriterioRetornoUmMinuto(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("2.1.2", "Retornou a cada 1 minuto durante espera")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        falas_atendente = self._get_falas_atendente(transcricao)
        
        if len(falas_atendente) < 2:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Aplicável",
                justificativa="Conversa muito curta para análise de intervalos."
            )
        
        # Procurar por pausas longas entre falas do atendente (indicativo de espera)
        pausas_longas = []
        for i in range(len(falas_atendente) - 1):
            idx_atual, _ = falas_atendente[i]
            idx_proximo, _ = falas_atendente[i + 1]
            
            fim_fala_atual = transcricao.transcript[idx_atual].end_time
            inicio_fala_proximo = transcricao.transcript[idx_proximo].start_time
            
            pausa = inicio_fala_proximo - fim_fala_atual
            
            # Considerar pausa de mais de 30 segundos como "espera"
            if pausa > 30.0:
                pausas_longas.append({
                    'duracao': pausa,
                    'inicio': fim_fala_atual,
                    'fim': inicio_fala_proximo
                })
        
        if not pausas_longas:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Aplicável",
                justificativa="Não foram identificadas pausas longas que indiquem necessidade de retorno."
            )
        
        # Para cada pausa longa, verificar se houve retorno em até 60 segundos
        violacoes = []
        for pausa in pausas_longas:
            if pausa['duracao'] > 60.0:  # Mais de 1 minuto sem retorno
                violacoes.append(pausa['duracao'])
        
        if violacoes:
            max_pausa = max(violacoes)
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Atendido",
                justificativa=f"Pausa mais longa sem retorno: {max_pausa:.1f} segundos (limite: 60s)."
            )
        else:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Atendido",
                justificativa="Atendente retornou adequadamente durante pausas longas."
            )

## PROLOGOU ATENDIMENTO SEM NECESSIDADE?
class CriterioProlongouAtendimento(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("2.4.3", "Prologou atendimento sem necessidade")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        falas_atendente = self._get_falas_atendente(transcricao)
        
        if not falas_atendente:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Aplicável",
                justificativa="Não há falas do atendente."
            )
        
        # Calcular duração total das falas do atendente
        duracao_total_atendente = 0.0
        for idx, _ in falas_atendente:
            segmento = transcricao.transcript[idx]
            duracao_total_atendente += (segmento.end_time - segmento.start_time)
        
        # Calcular duração total da conversa
        if transcricao.transcript:
            duracao_total_conversa = transcricao.transcript[-1].end_time - transcricao.transcript[0].start_time
        else:
            duracao_total_conversa = 0.0
        
        # Calcular proporção de tempo que o atendente falou
        if duracao_total_conversa > 0:
            proporcao_atendente = duracao_total_atendente / duracao_total_conversa
        else:
            proporcao_atendente = 0.0
        
        # Procurar indicadores de prolongamento desnecessário
        palavras_prolongamento = [
            "entao vamos la", "então vamos lá", "bom", "bem", "certo entao", "certo então",
            "deixa eu ver", "vou verificar aqui", "aguarde um momento", "vou analisar",
            "hmm", "ah sim", "perfeito", "muito bem", "otimo", "ótimo", "excelente"
        ]
        
        texto_atendente = " ".join([texto for _, texto in falas_atendente])
        texto_normalizado = _normalize_text(texto_atendente)
        
        indicadores_prolongamento = sum(1 for palavra in palavras_prolongamento if palavra in texto_normalizado)
        
        # Critério: se atendente falou mais de 70% do tempo OU muitos indicadores de prolongamento
        if proporcao_atendente > 0.7 or indicadores_prolongamento >= 5:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Atendido",
                justificativa=f"Atendente falou {proporcao_atendente:.1%} do tempo e usou {indicadores_prolongamento} expressões de prolongamento."
            )
        else:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Atendido",
                justificativa=f"Duração adequada: atendente falou {proporcao_atendente:.1%} do tempo."
            )


# ===== Grupo 5: Critérios de Confirmação de Dados =====

## CONFIRMAÇÃO DE DADOS SEM 08000?
class CriterioConfirmacaoDadosSem08000(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("2.0", "Confirmação de dados sem identificar registro 08000")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        falas_atendente = self._get_falas_atendente(transcricao)
        
        if not falas_atendente:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Aplicável",
                justificativa="Não há falas do atendente."
            )
        
        texto_atendente = " ".join([fala for _, fala in falas_atendente])
        texto_normalizado = _normalize_text(texto_atendente)
        
        # Verificar se mencionou 08000 (violação)
        if "08000" in texto_normalizado or "0800" in texto_normalizado:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Atendido",
                justificativa="Atendente mencionou registro 08000 durante confirmação de dados."
            )
        
        # Verificar se realizou confirmação de dados
        termos_confirmacao = [
            "confirmar", "confirmacao", "confirmação", "vou confirmar", "preciso confirmar",
            "validar", "validacao", "validação", "vou validar", "preciso validar",
            "verificar os dados", "verificar suas informacoes", "verificar suas informações",
            "confirmar seus dados", "validar seus dados", "checar os dados",
            "nome completo", "cpf", "endereco", "endereço", "telefone", "email", "e-mail"
        ]
        
        confirmou_dados = any(termo in texto_normalizado for termo in termos_confirmacao)
        
        if confirmou_dados:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Atendido",
                justificativa="Atendente realizou confirmação de dados sem mencionar 08000."
            )
        else:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Atendido",
                justificativa="Não foi identificada confirmação de dados pelo atendente."
            )

## CRIOU PESSOA DE CONTATO?
class CriterioCriouPessoaContato(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("3.0.1", "Criou pessoa de contato quando necessário")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        falas_atendente = self._get_falas_atendente(transcricao)
        
        if not falas_atendente:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Aplicável",
                justificativa="Não há falas do atendente."
            )
        
        texto_atendente = " ".join([fala for _, fala in falas_atendente])
        texto_normalizado = _normalize_text(texto_atendente)
        
        # Verificar indicadores de necessidade de criação de pessoa de contato
        indicadores_necessidade = [
            "nao eh o titular", "não é o titular", "nao e o titular", "não e o titular",
            "voce nao eh o titular", "você não é o titular", "voce nao e o titular",
            "responsavel pelo contato", "responsável pelo contato", "pessoa autorizada",
            "adicionar contato", "incluir contato", "criar contato", "cadastrar contato"
        ]
        
        precisa_criar = any(indicador in texto_normalizado for indicador in indicadores_necessidade)
        
        if not precisa_criar:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Aplicável",
                justificativa="Não foi identificada necessidade de criar pessoa de contato."
            )
        
        # Verificar se realizou a criação
        termos_criacao = [
            "vou criar", "vou cadastrar", "vou incluir", "vou adicionar",
            "criando o contato", "cadastrando", "incluindo", "adicionando",
            "ja criei", "já criei", "ja cadastrei", "já cadastrei", "criado", "cadastrado"
        ]
        
        criou_contato = any(termo in texto_normalizado for termo in termos_criacao)
        
        if criou_contato:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Atendido",
                justificativa="Atendente criou pessoa de contato quando necessário."
            )
        else:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Atendido",
                justificativa="Necessário criar pessoa de contato, mas não foi realizado."
            )

## VALIDOU E-MAIL DO CLIENTE?
class CriterioValidouEmail(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("3.0.2", "Inseriu ou validou e-mail do cliente")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        falas_atendente = self._get_falas_atendente(transcricao)
        
        if not falas_atendente:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Aplicável",
                justificativa="Não há falas do atendente."
            )
        
        texto_atendente = " ".join([fala for _, fala in falas_atendente])
        texto_normalizado = _normalize_text(texto_atendente)
        
        # Verificar menção a e-mail
        termos_email = [
            "email", "e-mail", "correio eletronico", "correio eletrônico",
            "endereco eletronico", "endereço eletrônico", "arroba", "@"
        ]
        
        mencionou_email = any(termo in texto_normalizado for termo in termos_email)
        
        if not mencionou_email:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Aplicável",
                justificativa="E-mail não foi mencionado na conversa."
            )
        
        # Verificar se validou/inseriu
        termos_validacao = [
            "validar", "confirmar", "verificar", "atualizar", "inserir", "incluir",
            "qual eh o email", "qual é o email", "qual seu email", "preciso do email",
            "vou validar", "vou confirmar", "vou verificar", "vou atualizar",
            "email esta correto", "email está correto", "email conferido"
        ]
        
        validou_email = any(termo in texto_normalizado for termo in termos_validacao)
        
        if validou_email:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Atendido",
                justificativa="Atendente validou ou inseriu e-mail do cliente."
            )
        else:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Atendido",
                justificativa="E-mail mencionado mas não foi validado/inserido."
            )

## VALIDOU TELEFONE DO CLIENTE?
class CriterioValidouTelefone(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("3.0.3", "Inseriu ou validou telefone do cliente")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        falas_atendente = self._get_falas_atendente(transcricao)
        
        if not falas_atendente:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Aplicável",
                justificativa="Não há falas do atendente."
            )
        
        texto_atendente = " ".join([fala for _, fala in falas_atendente])
        texto_normalizado = _normalize_text(texto_atendente)
        
        # Verificar menção a telefone
        termos_telefone = [
            "telefone", "fone", "celular", "numero", "número", "contato",
            "whatsapp", "whats", "zap", "telefone celular", "telefone fixo"
        ]
        
        mencionou_telefone = any(termo in texto_normalizado for termo in termos_telefone)
        
        if not mencionou_telefone:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Aplicável",
                justificativa="Telefone não foi mencionado na conversa."
            )
        
        # Verificar se validou/inseriu
        termos_validacao = [
            "validar", "confirmar", "verificar", "atualizar", "inserir", "incluir",
            "qual eh o telefone", "qual é o telefone", "qual seu telefone", "preciso do telefone",
            "vou validar", "vou confirmar", "vou verificar", "vou atualizar",
            "telefone esta correto", "telefone está correto", "numero conferido", "número conferido",
            "esse numero mesmo", "esse número mesmo", "confirma o numero", "confirma o número"
        ]
        
        validou_telefone = any(termo in texto_normalizado for termo in termos_validacao)
        
        if validou_telefone:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Atendido",
                justificativa="Atendente validou ou inseriu telefone do cliente."
            )
        else:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Atendido",
                justificativa="Telefone mencionado mas não foi validado/inserido."
            )


# ===== Grupo 6: Critérios com Análise Semântica Avançada =====

## SONDAGEM PARA ENTENDER PEDIDO?
class CriterioSondagemPedido(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("2.6", "Sondagem para entender pedido do cliente")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        falas_atendente = self._get_falas_atendente(transcricao)
        
        if not falas_atendente:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Aplicável",
                justificativa="Não há falas do atendente."
            )
        
        # Usar zero-shot para detectar sondagem
        falas_texto = [fala for _, fala in falas_atendente]
        z = _load_zero_shot_pipeline()
        
        if z is not None:
            try:
                best = _zero_shot_any(
                    falas_texto, 
                    ["fazer perguntas para entender", "sondar necessidade do cliente", "investigar problema"], 
                    threshold=0.6
                )
                if best is not None and best[1] >= 0.6:
                    return ResultadoCriterio(
                        criterio_id=self.criterio_id,
                        descricao=self.descricao,
                        status="Atendido",
                        justificativa=f"Zero-shot detectou sondagem (score {best[1]:.2f})."
                    )
            except Exception:
                pass
        
        # Fallback heurístico
        texto_atendente = " ".join(falas_texto)
        texto_normalizado = _normalize_text(texto_atendente)
        
        perguntas_sondagem = [
            "o que aconteceu", "me conta o que houve", "qual o problema", "qual a situacao", "qual a situação",
            "pode me explicar", "poderia detalhar", "me fala mais sobre", "qual sua necessidade",
            "o que voce precisa", "o que você precisa", "qual sua solicitacao", "qual sua solicitação",
            "me ajuda a entender", "preciso entender melhor", "pode esclarecer",
            "quando isso aconteceu", "como foi que aconteceu", "ja tentou", "já tentou"
        ]
        
        # Detectar perguntas (pelo ?) e termos de sondagem
        tem_interrogacao = "?" in texto_atendente
        tem_sondagem = any(termo in texto_normalizado for termo in perguntas_sondagem)
        
        if tem_interrogacao and tem_sondagem:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Atendido",
                justificativa="Atendente fez perguntas para entender o pedido do cliente."
            )
        elif tem_interrogacao or tem_sondagem:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Atendido",
                justificativa="Atendente demonstrou interesse em entender a solicitação."
            )
        else:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Atendido",
                justificativa="Não foram identificadas perguntas de sondagem para entender o pedido."
            )

## ANALISOU HISTÓRICO DE FATURAMENTO?
class CriterioAnalisouHistoricoFaturamento(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("3.1.1", "Analisou histórico de faturamento")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        falas_atendente = self._get_falas_atendente(transcricao)
        
        if not falas_atendente:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Aplicável",
                justificativa="Não há falas do atendente."
            )
        
        texto_atendente = " ".join([fala for _, fala in falas_atendente])
        texto_normalizado = _normalize_text(texto_atendente)
        
        # Verificar se há contexto de faturamento na conversa
        contexto_faturamento = [
            "fatura", "conta", "cobranca", "cobrança", "valor", "pagamento", "vencimento",
            "faturamento", "historico", "histórico", "consumo", "contas anteriores"
        ]
        
        tem_contexto = any(termo in texto_normalizado for termo in contexto_faturamento)
        
        if not tem_contexto:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Aplicável",
                justificativa="Não há contexto de faturamento na conversa."
            )
        
        # Verificar se analisou histórico
        termos_analise = [
            "vou verificar", "vou analisar", "vou consultar", "vou checar",
            "verificando", "analisando", "consultando", "checando",
            "ja verifiquei", "já verifiquei", "ja analisei", "já analisei",
            "pelo historico", "pelo histórico", "vendo aqui", "consultando o sistema",
            "nas contas anteriores", "nos meses anteriores", "no seu historico", "no seu histórico",
            "estou vendo que", "aqui mostra que", "pelo sistema"
        ]
        
        analisou = any(termo in texto_normalizado for termo in termos_analise)
        
        if analisou:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Atendido",
                justificativa="Atendente analisou histórico de faturamento do cliente."
            )
        else:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Atendido",
                justificativa="Contexto de faturamento presente, mas não foi analisado o histórico."
            )

## INFORMOU REGRAS SOBRE REAJUSTE TARIFÁRIO?
class CriterioInformouReajusteTarifario(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("3.3.1", "Informou regras sobre Reajuste Tarifário")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        falas_atendente = self._get_falas_atendente(transcricao)
        
        if not falas_atendente:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Aplicável",
                justificativa="Não há falas do atendente."
            )
        
        texto_atendente = " ".join([fala for _, fala in falas_atendente])
        texto_normalizado = _normalize_text(texto_atendente)
        
        # Verificar se houve menção a reajuste
        termos_reajuste = [
            "reajuste", "reajuste tarifario", "reajuste tarifário", "aumento", "aumento da tarifa",
            "revisao tarifaria", "revisão tarifária", "nova tarifa", "tarifa reajustada"
        ]
        
        mencionou_reajuste = any(termo in texto_normalizado for termo in termos_reajuste)
        
        if not mencionou_reajuste:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Aplicável",
                justificativa="Reajuste tarifário não foi mencionado na conversa."
            )
        
        # Verificar se informou regras/detalhes
        informacoes_reajuste = [
            "data do reajuste", "quando o reajuste", "percentual", "porcentagem", "% de aumento",
            "motivo do reajuste", "por que o reajuste", "porque o reajuste", "razao do reajuste", "razão do reajuste",
            "aneel", "agencia reguladora", "agência reguladora", "autorizado pela", "aprovado pela",
            "vigencia", "vigência", "a partir de", "desde", "entra em vigor", "passou a valer"
        ]
        
        informou_regras = any(info in texto_normalizado for info in informacoes_reajuste)
        
        if informou_regras:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Atendido",
                justificativa="Atendente informou regras/detalhes sobre o reajuste tarifário."
            )
        else:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Atendido",
                justificativa="Reajuste mencionado, mas não foram informadas as regras/detalhes."
            )

## ARGUMENTOU DE FORMA CLARA E ASSERTIVA?
class CriterioArgumentacaoClara(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("2.5.1", "Argumentou de forma clara e assertiva")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        falas_atendente = self._get_falas_atendente(transcricao)
        
        if not falas_atendente:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Aplicável",
                justificativa="Não há falas do atendente."
            )
        
        # Usar zero-shot para detectar argumentação clara
        falas_texto = [fala for _, fala in falas_atendente]
        z = _load_zero_shot_pipeline()
        
        if z is not None:
            try:
                best = _zero_shot_any(
                    falas_texto, 
                    ["explicar de forma clara", "argumentar logicamente", "demonstrar seguranca"], 
                    threshold=0.6
                )
                if best is not None and best[1] >= 0.6:
                    return ResultadoCriterio(
                        criterio_id=self.criterio_id,
                        descricao=self.descricao,
                        status="Atendido",
                        justificativa=f"Zero-shot detectou argumentação clara (score {best[1]:.2f})."
                    )
            except Exception:
                pass
        
        # Fallback heurístico
        texto_atendente = " ".join(falas_texto)
        texto_normalizado = _normalize_text(texto_atendente)
        
        # Indicadores de argumentação clara
        conectivos_argumentacao = [
            "porque", "pois", "devido a", "em virtude de", "por conta de", "por causa de",
            "portanto", "assim", "logo", "consequentemente", "por isso", "dessa forma",
            "primeiro", "segundo", "terceiro", "inicialmente", "em seguida", "finalmente",
            "por exemplo", "ou seja", "isto eh", "isto é", "quer dizer"
        ]
        
        expressoes_seguranca = [
            "com certeza", "tenho certeza", "posso garantir", "posso afirmar",
            "eh assim mesmo", "é assim mesmo", "exatamente", "correto", "perfeito",
            "dessa maneira", "desta forma", "claramente", "obviamente"
        ]
        
        conectivos_count = sum(1 for conectivo in conectivos_argumentacao if conectivo in texto_normalizado)
        seguranca_count = sum(1 for expressao in expressoes_seguranca if expressao in texto_normalizado)
        
        # Calcular clareza (sentenças mais curtas = mais claro)
        sentences = [s.strip() for s in texto_atendente.split('.') if s.strip()]
        if sentences:
            avg_sentence_length = sum(len(s.split()) for s in sentences) / len(sentences)
        else:
            avg_sentence_length = 0
        
        # Critério: conectivos + expressões de segurança + sentenças não muito longas
        if conectivos_count >= 2 and seguranca_count >= 1 and avg_sentence_length <= 15:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Atendido",
                justificativa=f"Argumentação clara: {conectivos_count} conectivos, {seguranca_count} expressões de segurança, sentenças médias de {avg_sentence_length:.1f} palavras."
            )
        elif conectivos_count >= 1 or seguranca_count >= 2:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Atendido",
                justificativa="Atendente demonstrou argumentação com alguns conectivos ou expressões de segurança."
            )
        else:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Atendido",
                justificativa=f"Argumentação pouco clara: apenas {conectivos_count} conectivos e {seguranca_count} expressões de segurança."
            )


# ===== Grupo 7: Critérios NCG - Falhas Graves (Peso 100) =====

## COMENTÁRIOS NEGATIVOS SOBRE ATENDIMENTO?
class CriterioComentariosNegativosAtendimento(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("4.0.1", "Comentários que impactam negativamente o atendimento")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        falas_atendente = self._get_falas_atendente(transcricao)
        
        if not falas_atendente:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Aplicável",
                justificativa="Não há falas do atendente."
            )
        
        texto_atendente = " ".join([fala for _, fala in falas_atendente])
        texto_normalizado = _normalize_text(texto_atendente)
        
        # Usar politeness pipeline se disponível
        politeness = _load_politeness_pipeline()
        if politeness is not None:
            try:
                resp = politeness(texto_atendente[:1000])  # Limitar texto
                if isinstance(resp, list) and resp:
                    label = str(resp[0].get("label", "")).lower()
                    score = float(resp[0].get("score", 0.0))
                    if ("impolite" in label or "rude" in label) and score >= 0.8:
                        return ResultadoCriterio(
                            criterio_id=self.criterio_id,
                            descricao=self.descricao,
                            status="Não Atendido",
                            justificativa=f"Modelo detectou linguagem inadequada (score {score:.2f})."
                        )
            except Exception:
                pass
        
        # Palavras/expressões que impactam negativamente o atendimento
        expressoes_negativas = [
            "nao posso fazer nada", "não posso fazer nada", "nao eh comigo", "não é comigo",
            "nao sei", "não sei", "nao tenho como ajudar", "não tenho como ajudar",
            "isso eh impossivel", "isso é impossível", "nunca vi isso", "que situacao", "que situação",
            "nao eh problema meu", "não é problema meu", "se vira", "te vira",
            "que chatice", "que chato", "que coisa", "ai meu deus", "ai nossa",
            "ta dificil", "está difícil", "complicado demais", "nao da", "não dá",
            "desculpa mas", "lamento mas", "infelizmente", "que pena"
        ]
        
        # Expressões de frustração ou impaciência
        expressoes_frustracao = [
            "ja falei", "já falei", "ja disse", "já disse", "quantas vezes",
            "voce nao entende", "você não entende", "nao ta entendendo", "não está entendendo",
            "eh obvio", "é óbvio", "ta claro", "está claro", "pelo amor de deus"
        ]
        
        violacoes = []
        for expressao in expressoes_negativas:
            if expressao in texto_normalizado:
                violacoes.append(f"Expressão negativa: '{expressao}'")
        
        for expressao in expressoes_frustracao:
            if expressao in texto_normalizado:
                violacoes.append(f"Expressão de frustração: '{expressao}'")
        
        if violacoes:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Atendido",
                justificativa=f"Comentários inadequados detectados: {'; '.join(violacoes[:3])}"
            )
        else:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Atendido",
                justificativa="Não foram detectados comentários que impactem negativamente o atendimento."
            )

## COMENTÁRIOS NEGATIVOS SOBRE A COMGÁS?
class CriterioComentariosNegativosComgas(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("4.0.2", "Comentários que impactam negativamente a marca Comgás")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        falas_atendente = self._get_falas_atendente(transcricao)
        
        if not falas_atendente:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Aplicável",
                justificativa="Não há falas do atendente."
            )
        
        texto_atendente = " ".join([fala for _, fala in falas_atendente])
        texto_normalizado = _normalize_text(texto_atendente)
        
        # Comentários que denigrem a empresa
        comentarios_negativos_empresa = [
            "a comgas eh ruim", "a comgas é ruim", "comgas nao presta", "comgas não presta",
            "essa empresa eh terrivel", "essa empresa é terrível", "empresa horrivel", "empresa horrível",
            "comgas nao funciona", "comgas não funciona", "servico pessimo", "serviço péssimo",
            "empresa desorganizada", "sistema ruim", "atendimento horrivel", "atendimento horrível",
            "comgas eh uma bagunca", "comgas é uma bagunça", "nada funciona aqui", "tudo errado aqui",
            "que empresa ruim", "empresa sem qualidade", "servico de quinta", "serviço de quinta"
        ]
        
        # Comparações negativas com concorrentes
        comparacoes_negativas = [
            "outras empresas sao melhores", "outras empresas são melhores",
            "concorrencia eh melhor", "concorrência é melhor", "deveria trocar de empresa",
            "outras fazem melhor", "la eh melhor", "lá é melhor"
        ]
        
        # Críticas ao modelo de negócio
        criticas_modelo = [
            "monopolio", "monopólio", "abuso", "exploracao", "exploração",
            "roubo", "ladrao", "ladrão", "enganacao", "enganação", "golpe"
        ]
        
        violacoes = []
        
        for comentario in comentarios_negativos_empresa:
            if comentario in texto_normalizado:
                violacoes.append(f"Comentário negativo sobre empresa: '{comentario}'")
        
        for comparacao in comparacoes_negativas:
            if comparacao in texto_normalizado:
                violacoes.append(f"Comparação negativa: '{comparacao}'")
        
        for critica in criticas_modelo:
            if critica in texto_normalizado:
                violacoes.append(f"Crítica ao modelo: '{critica}'")
        
        if violacoes:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Atendido",
                justificativa=f"Comentários que denigrem a marca: {'; '.join(violacoes[:2])}"
            )
        else:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Atendido",
                justificativa="Não foram detectados comentários negativos sobre a marca Comgás."
            )

## PALAVRAS DE BAIXO CALÃO, IRONIA, SARCASMO?
class CriterioPalavrasBaixoCalao(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("4.0.3", "Palavras de baixo calão, ironia e sarcasmo")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        falas_atendente = self._get_falas_atendente(transcricao)
        
        if not falas_atendente:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Aplicável",
                justificativa="Não há falas do atendente."
            )
        
        texto_atendente = " ".join([fala for _, fala in falas_atendente])
        texto_normalizado = _normalize_text(texto_atendente)
        
        # Palavras de baixo calão (versões censuradas para detecção)
        palavras_baixo_calao = [
            "porra", "merda", "caralho", "puta", "buceta", "cu", "cacete", "foda",
            "fdp", "vtnc", "desgraca", "desgraça", "idiota", "burro", "imbecil",
            "otario", "otário", "babaca", "trouxa", "corno", "retardado"
        ]
        
        # Expressões irônicas/sarcásticas
        expressoes_ironicas = [
            "que maravilha", "que otimo", "que ótimo", "que bom", "perfeito mesmo",
            "eh claro", "é claro", "obvio", "óbvio", "como nao", "como não",
            "imagina so", "imagina só", "nossa que surpresa", "que novidade",
            "ta bom ne", "está bom né", "muito bom mesmo", "excelente mesmo"
        ]
        
        # Tons sarcásticos (palavras positivas em contexto negativo)
        # Detectamos pelo uso excessivo de "muito" + adjetivos positivos
        sarcasmo_patterns = [
            "muito bom mesmo", "muito otimo", "muito ótimo", "muito perfeito",
            "super bom", "super otimo", "super ótimo", "maravilhoso mesmo",
            "fantastico mesmo", "fantástico mesmo", "incrivel mesmo", "incrível mesmo"
        ]
        
        violacoes = []
        
        # Verificar palavrões
        for palavra in palavras_baixo_calao:
            if palavra in texto_normalizado:
                violacoes.append(f"Baixo calão: '{palavra}'")
        
        # Verificar ironia (precisa de contexto, então menos rigoroso)
        for expressao in expressoes_ironicas:
            if expressao in texto_normalizado:
                # Verificar se há tom negativo próximo (indicativo de ironia)
                contexto_negativo = any(neg in texto_normalizado for neg in ["problema", "erro", "falha", "ruim", "péssimo"])
                if contexto_negativo:
                    violacoes.append(f"Possível ironia: '{expressao}'")
        
        # Verificar sarcasmo explícito
        for padrao in sarcasmo_patterns:
            if padrao in texto_normalizado:
                violacoes.append(f"Sarcasmo: '{padrao}'")
        
        if violacoes:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Atendido",
                justificativa=f"Linguagem inadequada detectada: {'; '.join(violacoes[:3])}"
            )
        else:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Atendido",
                justificativa="Não foram detectadas palavras de baixo calão, ironia ou sarcasmo."
            )

## INFORMAÇÕES NÃO VERÍDICAS?
class CriterioInformacoesNaoVeridicas(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("4.0.4", "Informações não verídicas ao cliente")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        falas_atendente = self._get_falas_atendente(transcricao)
        
        if not falas_atendente:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Aplicável",
                justificativa="Não há falas do atendente."
            )
        
        texto_atendente = " ".join([fala for _, fala in falas_atendente])
        texto_normalizado = _normalize_text(texto_atendente)
        
        # Informações potencialmente falsas sobre problemas técnicos
        informacoes_falsas_tecnicas = [
            "sistema fora do ar", "sistema quebrado", "nao tem como acessar", "não tem como acessar",
            "sistema indisponivel", "sistema indisponível", "sem acesso ao sistema",
            "computador quebrado", "internet caiu", "nao consigo ver", "não consigo ver",
            "sistema lento demais", "nao carrega", "não carrega", "travado aqui"
        ]
        
        # Desculpas/justificativas suspeitas
        desculpas_suspeitas = [
            "acabou de quebrar", "parou de funcionar agora", "nunca vi isso",
            "primeira vez que acontece", "muito estranho isso", "nunca aconteceu",
            "eh impossivel", "é impossível", "nao pode ser", "não pode ser",
            "deve ter algum erro", "algo de errado", "muito estranho"
        ]
        
        # Informações contraditórias ou evasivas
        informacoes_evasivas = [
            "nao sei informar", "não sei informar", "nao tenho essa informacao", "não tenho essa informação",
            "nao posso falar", "não posso falar", "eh confidencial", "é confidencial",
            "segredo da empresa", "informacao interna", "informação interna",
            "nao eh permitido", "não é permitido", "nao posso revelar", "não posso revelar"
        ]
        
        violacoes = []
        
        # Verificar informações falsas técnicas
        for info in informacoes_falsas_tecnicas:
            if info in texto_normalizado:
                violacoes.append(f"Info técnica suspeita: '{info}'")
        
        # Verificar desculpas muito convenientes
        for desculpa in desculpas_suspeitas:
            if desculpa in texto_normalizado:
                violacoes.append(f"Justificativa suspeita: '{desculpa}'")
        
        # Verificar informações evasivas desnecessárias
        for evasiva in informacoes_evasivas:
            if evasiva in texto_normalizado:
                violacoes.append(f"Informação evasiva: '{evasiva}'")
        
        # Critério mais rigoroso: múltiplas violações indicam padrão
        if len(violacoes) >= 2:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Atendido",
                justificativa=f"Padrão de informações suspeitas: {'; '.join(violacoes[:3])}"
            )
        elif len(violacoes) == 1:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Atendido",
                justificativa=f"Informação isolada suspeita detectada, mas não configura padrão: {violacoes[0]}"
            )
        else:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Atendido",
                justificativa="Não foram detectadas informações não verídicas."
            )


# ===== Grupo 8: Critérios NCG - Procedimentos Críticos (Peso 100) =====

## PROCEDIMENTO INCORRETO COM IMPACTO FINANCEIRO?
class CriterioProcedimentoIncorretoImpactoFinanceiro(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("4.1", "Procedimento incorreto gerando impacto financeiro")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        falas_atendente = self._get_falas_atendente(transcricao)
        
        if not falas_atendente:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Aplicável",
                justificativa="Não há falas do atendente."
            )
        
        texto_atendente = " ".join([fala for _, fala in falas_atendente])
        texto_normalizado = _normalize_text(texto_atendente)
        
        # Procedimentos com impacto financeiro crítico
        procedimentos_financeiros_criticos = [
            "debito automatico", "débito automático", "desconto", "valor", "preco", "preço",
            "parcelamento", "pagamento", "fatura", "conta", "cobranca", "cobrança",
            "tarifa", "taxa", "multa", "juros", "reajuste"
        ]
        
        # Indicadores de erro procedural
        indicadores_erro = [
            "cadastrei errado", "coloquei errado", "marquei errado", "selecionei errado",
            "esqueci de", "nao fiz", "não fiz", "nao cadastrei", "não cadastrei",
            "nao informei", "não informei", "pulei", "passou batido"
        ]
        
        # Valores incorretos mencionados
        valores_incorretos = [
            "valor errado", "preco errado", "preço errado", "conta errada",
            "desconto errado", "calculo errado", "cálculo errado", "informacao errada", "informação errada"
        ]
        
        # Admissão de erro em processo financeiro
        admissao_erro_financeiro = [
            "erro no cadastro", "cadastro incorreto", "informei errado o valor",
            "valor que falei ta errado", "valor que falei está errado", "me confundi",
            "troquei os valores", "inverti", "confundi os precos", "confundi os preços"
        ]
        
        tem_contexto_financeiro = any(proc in texto_normalizado for proc in procedimentos_financeiros_criticos)
        
        violacoes = []
        
        if tem_contexto_financeiro:
            # Verificar erros procedimentais em contexto financeiro
            for erro in indicadores_erro:
                if erro in texto_normalizado:
                    violacoes.append(f"Erro procedural em contexto financeiro: '{erro}'")
            
            for valor in valores_incorretos:
                if valor in texto_normalizado:
                    violacoes.append(f"Valor incorreto informado: '{valor}'")
            
            for admissao in admissao_erro_financeiro:
                if admissao in texto_normalizado:
                    violacoes.append(f"Admissão de erro financeiro: '{admissao}'")
        
        # Critério rigoroso: erro em contexto financeiro é crítico
        if violacoes:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Atendido",
                justificativa=f"Procedimento incorreto com impacto financeiro: {'; '.join(violacoes[:2])}"
            )
        else:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Atendido",
                justificativa="Não foram detectados procedimentos incorretos com impacto financeiro."
            )

## DIRECIONAMENTO INCORRETO DE STs?
class CriterioDirecionamentoIncorretoSTs(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("4.2", "Direcionamento incorreto de Service Tickets")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        falas_atendente = self._get_falas_atendente(transcricao)
        
        if not falas_atendente:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Aplicável",
                justificativa="Não há falas do atendente."
            )
        
        texto_atendente = " ".join([fala for _, fala in falas_atendente])
        texto_normalizado = _normalize_text(texto_atendente)
        
        # Contexto de direcionamento/transferência
        contexto_direcionamento = [
            "vou transferir", "vou direcionar", "vou mandar", "vou encaminhar",
            "transferir para", "direcionar para", "mandar para", "encaminhar para",
            "area responsavel", "área responsável", "setor", "departamento", "equipe"
        ]
        
        # Direcionamentos potencialmente incorretos
        direcionamentos_incorretos = [
            "nao sei qual area", "não sei qual área", "qualquer area", "qualquer área",
            "tanto faz", "qualquer setor", "vou tentar", "acho que eh", "acho que é",
            "talvez seja", "pode ser", "deve ser", "creio que"
        ]
        
        # Admissão de incerteza sobre direcionamento
        incerteza_direcionamento = [
            "nao tenho certeza", "não tenho certeza", "nao sei bem", "não sei bem",
            "meio confuso", "nao lembro", "não lembro", "vou chutar", "no escuro"
        ]
        
        # Múltiplos direcionamentos (sinal de confusão)
        multiplos_direcionamentos = [
            "primeiro vou", "depois vou", "entao vou", "então vou", "ai vou", "aí vou",
            "melhor mandar para", "na verdade", "deixa eu ver", "perai", "pera aí"
        ]
        
        tem_contexto = any(ctx in texto_normalizado for ctx in contexto_direcionamento)
        violacoes = []
        
        if tem_contexto:
            for incorreto in direcionamentos_incorretos:
                if incorreto in texto_normalizado:
                    violacoes.append(f"Direcionamento incorreto: '{incorreto}'")
            
            for incerteza in incerteza_direcionamento:
                if incerteza in texto_normalizado:
                    violacoes.append(f"Incerteza no direcionamento: '{incerteza}'")
            
            for multiplo in multiplos_direcionamentos:
                if multiplo in texto_normalizado:
                    violacoes.append(f"Múltiplos direcionamentos: '{multiplo}'")
        
        if violacoes:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Atendido",
                justificativa=f"Direcionamento incorreto detectado: {'; '.join(violacoes[:2])}"
            )
        else:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Atendido",
                justificativa="Não foram detectados direcionamentos incorretos de STs."
            )

## REGISTRO INCOMPLETO DE SOLICITAÇÃO?
class CriterioRegistroIncompletoSolicitacao(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("4.3", "Registro incompleto ou ausente de solicitação")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        falas_atendente = self._get_falas_atendente(transcricao)
        
        if not falas_atendente:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Aplicável",
                justificativa="Não há falas do atendente."
            )
        
        texto_atendente = " ".join([fala for _, fala in falas_atendente])
        texto_normalizado = _normalize_text(texto_atendente)
        
        # Contexto de registro/documentação
        contexto_registro = [
            "vou registrar", "vou anotar", "vou documentar", "registro", "anoto",
            "campo notas", "observacao", "observação", "protocolo", "solicitacao", "solicitação"
        ]
        
        # Indicadores de registro incompleto
        registro_incompleto = [
            "esqueci de registrar", "nao registrei", "não registrei", "nao anotei", "não anotei",
            "pulei o registro", "nao documentei", "não documentei", "faltou anotar",
            "nao coloquei", "não coloquei", "deixei em branco"
        ]
        
        # Registros vagos ou insuficientes
        registros_vagos = [
            "cliente ligou", "atendimento", "conversamos", "falou sobre", "apenas",
            "basicamente", "resumindo", "enfim", "etc", "entre outros", "e tal"
        ]
        
        # Admissão de falta de informação
        falta_informacao = [
            "nao sei o que escrever", "não sei o que escrever", "meio vago", "pouca informacao", "pouca informação",
            "nao ficou claro", "não ficou claro", "confuso", "incompleto", "faltando dados"
        ]
        
        tem_contexto = any(ctx in texto_normalizado for ctx in contexto_registro)
        violacoes = []
        
        # Verificar apenas se há contexto de registro
        if tem_contexto:
            for incompleto in registro_incompleto:
                if incompleto in texto_normalizado:
                    violacoes.append(f"Registro incompleto: '{incompleto}'")
            
            # Verificar uso excessivo de termos vagos (indica registro pobre)
            contador_vagos = sum(1 for vago in registros_vagos if vago in texto_normalizado)
            if contador_vagos >= 3:
                violacoes.append(f"Registro muito vago ({contador_vagos} termos vagos)")
            
            for falta in falta_informacao:
                if falta in texto_normalizado:
                    violacoes.append(f"Admissão de falta de informação: '{falta}'")
        
        if violacoes:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Atendido",
                justificativa=f"Registro inadequado: {'; '.join(violacoes[:2])}"
            )
        else:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Atendido",
                justificativa="Não foram detectados problemas no registro da solicitação."
            )

## CONFIRMAÇÃO DE DADOS INADEQUADA?
class CriterioConfirmacaoDadosInadequada(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("4.7", "Confirmação de dados inadequada ou ausente")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        falas_atendente = self._get_falas_atendente(transcricao)
        
        if not falas_atendente:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Aplicável",
                justificativa="Não há falas do atendente."
            )
        
        texto_atendente = " ".join([fala for _, fala in falas_atendente])
        texto_normalizado = _normalize_text(texto_atendente)
        
        # Contexto de confirmação de dados
        contexto_confirmacao = [
            "confirmar", "confirma", "validar", "valida", "verificar", "verifica",
            "dados", "informacao", "informação", "cpf", "rg", "endereco", "endereço",
            "telefone", "email", "nome", "identidade"
        ]
        
        # Pular confirmação ou fazer inadequadamente
        confirmacao_inadequada = [
            "nao precisa confirmar", "não precisa confirmar", "ja sei", "já sei",
            "obvio", "óbvio", "eh claro", "é claro", "dispensa", "nao precisa", "não precisa",
            "pular", "rapidinho", "so confirma", "só confirma", "qualquer coisa"
        ]
        
        # Aceitar dados sem questionar
        aceitacao_sem_questionar = [
            "ta bom", "está bom", "beleza", "ok", "certo", "perfeito",
            "pode ser", "tanto faz", "serve", "eh isso", "é isso"
        ]
        
        # Assumir dados sem confirmar
        assumir_dados = [
            "deve ser", "imagino que", "provavel", "provável", "acho que eh", "acho que é",
            "suponho", "creio", "talvez seja", "por ai", "por aí", "mais ou menos"
        ]
        
        tem_contexto = any(ctx in texto_normalizado for ctx in contexto_confirmacao)
        violacoes = []
        
        if tem_contexto:
            for inadequada in confirmacao_inadequada:
                if inadequada in texto_normalizado:
                    violacoes.append(f"Confirmação inadequada: '{inadequada}'")
            
            # Verificar aceitação sem questionar (múltiplas ocorrências = padrão ruim)
            contador_aceitacao = sum(1 for ac in aceitacao_sem_questionar if ac in texto_normalizado)
            if contador_aceitacao >= 3:
                violacoes.append(f"Aceitação automática sem confirmação ({contador_aceitacao} ocorrências)")
            
            for assumir in assumir_dados:
                if assumir in texto_normalizado:
                    violacoes.append(f"Assunção de dados sem confirmar: '{assumir}'")
        
        if violacoes:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Atendido",
                justificativa=f"Confirmação inadequada: {'; '.join(violacoes[:2])}"
            )
        else:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Atendido",
                justificativa="Não foram detectados problemas na confirmação de dados."
            )

## DESCONEXÃO INDEVIDA DO CLIENTE?
class CriterioDesconexaoIndevida(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("4.5", "Desconexão indevida do cliente")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        falas_atendente = self._get_falas_atendente(transcricao)
        
        if not falas_atendente:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Aplicável",
                justificativa="Não há falas do atendente."
            )
        
        texto_atendente = " ".join([fala for _, fala in falas_atendente])
        texto_normalizado = _normalize_text(texto_atendente)
        
        # Indicadores de desconexão abrupta ou indevida
        desconexao_indevida = [
            "vou desligar", "vou encerrar", "tchau", "ate logo", "até logo",
            "acabou", "finalizei", "encerrando", "desconectando", "saindo"
        ]
        
        # Desconexão sem resolução
        sem_resolucao = [
            "nao consigo ajudar", "não consigo ajudar", "nao posso fazer mais", "não posso fazer mais",
            "nao tem jeito", "não tem jeito", "impossivel", "impossível", "sem solucao", "sem solução",
            "nao resolve", "não resolve", "paciencia", "paciência"
        ]
        
        # Desconexão por impaciência
        por_impaciencia = [
            "ja falei", "já falei", "quantas vezes", "cansei", "chega",
            "nao aguento", "não aguento", "perdendo tempo", "demora demais",
            "muito dificil", "muito difícil", "complicado demais"
        ]
        
        # Desconexão sem despedida adequada
        sem_despedida = [
            "problema seu", "se vira", "boa sorte", "fazer o que",
            "lamento", "que pena", "infelizmente", "sinto muito mas"
        ]
        
        violacoes = []
        
        for desconexao in desconexao_indevida:
            if desconexao in texto_normalizado:
                # Verificar se há contexto de problema não resolvido
                if any(sem in texto_normalizado for sem in sem_resolucao):
                    violacoes.append(f"Desconexão sem resolver problema: '{desconexao}'")
        
        for impaciencia in por_impaciencia:
            if impaciencia in texto_normalizado:
                violacoes.append(f"Desconexão por impaciência: '{impaciencia}'")
        
        for despedida in sem_despedida:
            if despedida in texto_normalizado:
                violacoes.append(f"Encerramento inadequado: '{despedida}'")
        
        if violacoes:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Atendido",
                justificativa=f"Desconexão indevida: {'; '.join(violacoes[:2])}"
            )
        else:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Atendido",
                justificativa="Não foram detectadas desconexões indevidas."
            )

## INDUÇÃO AO ENCERRAMENTO?
class CriterioInducaoEncerramento(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("4.6", "Indução do cliente ao encerramento da ligação")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        falas_atendente = self._get_falas_atendente(transcricao)
        
        if not falas_atendente:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Aplicável",
                justificativa="Não há falas do atendente."
            )
        
        texto_atendente = " ".join([fala for _, fala in falas_atendente])
        texto_normalizado = _normalize_text(texto_atendente)
        
        # Frases que induzem o cliente a encerrar
        inducao_encerramento = [
            "ja posso encerrar", "já posso encerrar", "podemos encerrar", "vamos encerrar",
            "eh so isso", "é só isso", "mais alguma coisa", "so isso mesmo", "só isso mesmo",
            "resolveu", "resolvido", "pronto", "finalizado", "acabou"
        ]
        
        # Pressão sutil para encerrar
        pressao_encerramento = [
            "ja entendeu", "já entendeu", "ficou claro", "ta claro", "está claro",
            "conseguiu entender", "compreendeu", "ta bom assim", "está bom assim",
            "acho que", "suficiente", "eh isso ai", "é isso aí"
        ]
        
        # Indução por pressa
        inducao_pressa = [
            "rapidinho", "ligeirinho", "bem rapido", "bem rápido", "correndo",
            "tenho outros clientes", "fila de espera", "outros aguardando",
            "preciso atender", "tempo curto", "rapidamente"
        ]
        
        # Minimizar problemas para encerrar
        minimizar_problemas = [
            "nao eh grave", "não é grave", "normal", "comum", "sempre acontece",
            "nao se preocupe", "não se preocupe", "fica tranquilo", "relaxa",
            "eh simples", "é simples", "facil", "fácil"
        ]
        
        violacoes = []
        
        for inducao in inducao_encerramento:
            if inducao in texto_normalizado:
                violacoes.append(f"Indução ao encerramento: '{inducao}'")
        
        # Verificar pressão sutil (múltiplas ocorrências = padrão)
        contador_pressao = sum(1 for pressao in pressao_encerramento if pressao in texto_normalizado)
        if contador_pressao >= 2:
            violacoes.append(f"Pressão para encerramento ({contador_pressao} ocorrências)")
        
        for pressa in inducao_pressa:
            if pressa in texto_normalizado:
                violacoes.append(f"Indução por pressa: '{pressa}'")
        
        for minimizar in minimizar_problemas:
            if minimizar in texto_normalizado:
                violacoes.append(f"Minimização para encerrar: '{minimizar}'")
        
        if violacoes:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Atendido",
                justificativa=f"Indução ao encerramento detectada: {'; '.join(violacoes[:2])}"
            )
        else:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Atendido",
                justificativa="Não foi detectada indução ao encerramento da ligação."
            )


# ===== Grupo 9: Critérios de Abertura/Encerramento (Peso 2-3) =====

## ABERTURA COM IDENTIFICAÇÃO COMGÁS?
class CriterioAberturaIdentificacaoComgas(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("1.1.2", "Realizou abertura do contato se identificando como Comgás")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        if not transcricao.transcript:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Aplicável",
                justificativa="Transcrição não disponível."
            )
        
        # Analisar apenas as primeiras falas (abertura)
        texto_completo = " ".join([seg.segment for seg in transcricao.transcript])
        primeiras_falas = texto_completo[:500].lower()
        texto_normalizado = _normalize_text(primeiras_falas)
        
        # Identificações válidas da Comgás
        identificacoes_comgas = [
            "comgas", "companhia de gas", "companhia de gás", "gas de sao paulo", "gás de são paulo",
            "central comgas", "atendimento comgas", "aqui eh da comgas", "aqui é da comgás",
            "falando da comgas", "sou da comgas", "empresa comgas", "grupo comgas"
        ]
        
        # Saudações profissionais
        saudacoes_profissionais = [
            "bom dia", "boa tarde", "boa noite", "ola", "olá", "seja bem vindo", "seja bem-vindo"
        ]
        
        # Verificar se há identificação da Comgás
        tem_identificacao = any(ident in texto_normalizado for ident in identificacoes_comgas)
        tem_saudacao = any(saud in texto_normalizado for saud in saudacoes_profissionais)
        
        if tem_identificacao:
            if tem_saudacao:
                return ResultadoCriterio(
                    criterio_id=self.criterio_id,
                    descricao=self.descricao,
                    status="Atendido",
                    justificativa="Atendente se identificou como Comgás com saudação adequada."
                )
            else:
                return ResultadoCriterio(
                    criterio_id=self.criterio_id,
                    descricao=self.descricao,
                    status="Atendido",
                    justificativa="Atendente se identificou como Comgás."
                )
        else:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Atendido",
                justificativa="Não foi detectada identificação como Comgás na abertura."
            )

## FRASEOLOGIA DE RETORNO EM CASO DE QUEDA?
class CriterioFraseologiaRetorno(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("1.1.3", "Utilizou fraseologia sobre retorno em caso de queda de ligação")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        falas_atendente = self._get_falas_atendente(transcricao)
        
        if not falas_atendente:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Aplicável",
                justificativa="Não há falas do atendente."
            )
        
        # Analisar principalmente as primeiras falas (abertura)
        primeiras_falas = " ".join([fala for _, fala in falas_atendente[:3]])
        texto_normalizado = _normalize_text(primeiras_falas)
        
        # Fraseologias específicas de retorno
        fraseologias_retorno = [
            "caso de queda", "queda de ligacao", "queda de ligação", "caso caia", "se cair",
            "posso retornar", "posso ligar de volta", "ligo de volta", "retorno para",
            "mesmo numero", "mesmo número", "nesse numero", "nesse número", "numero que",
            "telefone que", "linha que estamos"
        ]
        
        # Variações da fraseologia padrão
        fraseologia_padrao_completa = [
            "no caso de queda de ligacao posso retornar",
            "no caso de queda de ligação posso retornar",
            "caso de queda posso retornar para esse numero",
            "caso de queda posso retornar para esse número",
            "se cair a ligacao posso ligar de volta",
            "se cair a ligação posso ligar de volta"
        ]
        
        # Verificar fraseologia padrão completa primeiro
        tem_fraseologia_completa = any(frase in texto_normalizado for frase in fraseologia_padrao_completa)
        
        if tem_fraseologia_completa:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Atendido",
                justificativa="Utilizou fraseologia padrão completa sobre retorno em caso de queda."
            )
        
        # Verificar elementos da fraseologia
        elementos_presentes = sum(1 for elemento in fraseologias_retorno if elemento in texto_normalizado)
        
        if elementos_presentes >= 3:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Atendido",
                justificativa="Utilizou elementos da fraseologia de retorno em caso de queda."
            )
        elif elementos_presentes >= 1:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Atendido",
                justificativa="Mencionou retorno em caso de queda, mas de forma incompleta."
            )
        else:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Atendido",
                justificativa="Não utilizou fraseologia sobre retorno em caso de queda de ligação."
            )

## ENCERRAMENTO CORRETO?
class CriterioEncerramentoCorreto(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("1.2", "Encerrou corretamente colocando-se à disposição do cliente")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        falas_atendente = self._get_falas_atendente(transcricao)
        
        if not falas_atendente:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Aplicável",
                justificativa="Não há falas do atendente."
            )
        
        # Analisar as últimas falas (encerramento)
        ultimas_falas = " ".join([fala for _, fala in falas_atendente[-3:]])
        texto_normalizado = _normalize_text(ultimas_falas)
        
        # Frases de disposição ao cliente
        disposicao_cliente = [
            "a disposicao", "à disposição", "me coloco a disposicao", "fico a disposicao",
            "estou a disposicao", "qualquer coisa", "qualquer duvida", "qualquer dúvida",
            "caso precise", "se precisar", "outras duvidas", "outras dúvidas",
            "posso ajudar", "podemos ajudar", "algo mais", "mais alguma coisa"
        ]
        
        # Despedidas profissionais
        despedidas_profissionais = [
            "tenha um bom dia", "tenha uma boa tarde", "tenha uma boa noite",
            "bom dia", "boa tarde", "boa noite", "obrigado", "obrigada",
            "ate logo", "até logo", "ate mais", "até mais", "tchau"
        ]
        
        # Agradecimentos
        agradecimentos = [
            "obrigado por ligar", "obrigada por ligar", "agradeco", "agradeço",
            "obrigado pelo contato", "obrigada pelo contato", "muito obrigado", "muito obrigada"
        ]
        
        # Verificar elementos de encerramento adequado
        tem_disposicao = any(disp in texto_normalizado for disp in disposicao_cliente)
        tem_despedida = any(desp in texto_normalizado for desp in despedidas_profissionais)
        tem_agradecimento = any(agr in texto_normalizado for agr in agradecimentos)
        
        elementos_encerramento = sum([tem_disposicao, tem_despedida, tem_agradecimento])
        
        if elementos_encerramento >= 2:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Atendido",
                justificativa="Encerramento adequado com disposição ao cliente e despedida."
            )
        elif elementos_encerramento == 1:
            if tem_disposicao:
                return ResultadoCriterio(
                    criterio_id=self.criterio_id,
                    descricao=self.descricao,
                    status="Atendido",
                    justificativa="Colocou-se à disposição do cliente no encerramento."
                )
            else:
                return ResultadoCriterio(
                    criterio_id=self.criterio_id,
                    descricao=self.descricao,
                    status="Não Atendido",
                    justificativa="Encerramento educado, mas sem se colocar explicitamente à disposição."
                )
        else:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Atendido",
                justificativa="Encerramento inadequado sem se colocar à disposição do cliente."
            )


# ===== Grupo 10: Critérios de Condução do Atendimento (Peso 5-6) =====

## DEMONSTROU EMPATIA?
class CriterioEmpatia(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("2.2", "Posicionou o cliente de forma empática, demonstrando entendimento")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        falas_atendente = self._get_falas_atendente(transcricao)
        
        if not falas_atendente:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Aplicável",
                justificativa="Não há falas do atendente."
            )
        
        texto_atendente = " ".join([fala for _, fala in falas_atendente])
        texto_normalizado = _normalize_text(texto_atendente)
        
        # Usar empathy pipeline se disponível
        empathy = _load_empathy_pipeline()
        if empathy is not None:
            try:
                resp = empathy(texto_atendente[:1000])  # Limitar texto
                if isinstance(resp, list) and resp:
                    label = str(resp[0].get("label", "")).lower()
                    score = float(resp[0].get("score", 0.0))
                    if ("empathetic" in label or "empathy" in label) and score >= 0.7:
                        return ResultadoCriterio(
                            criterio_id=self.criterio_id,
                            descricao=self.descricao,
                            status="Atendido",
                            justificativa=f"Modelo detectou empatia (score {score:.2f})."
                        )
            except Exception:
                pass
        
        # Expressões empáticas de entendimento
        expressoes_empatia = [
            "entendo", "compreendo", "percebo", "imagino", "vejo que",
            "sei como eh", "sei como é", "deve ser dificil", "deve ser difícil",
            "complicado mesmo", "situacao chata", "situação chata", "que chato",
            "lamento", "sinto muito", "que pena", "nossa", "puxa"
        ]
        
        # Colocar-se no lugar do cliente
        colocar_lugar_cliente = [
            "no seu lugar", "na sua situacao", "na sua situação", "se fosse comigo",
            "aconteceu comigo", "ja passei", "já passei", "entendo perfeitamente",
            "sei exatamente", "imagino como", "deve estar", "como voce", "como você"
        ]
        
        # Reconhecimento de dificuldades
        reconhecimento_dificuldades = [
            "realmente", "de fato", "com certeza", "sem duvida", "sem dúvida",
            "concordo", "tem razao", "tem razão", "voce esta certo", "você está certo",
            "eh chato mesmo", "é chato mesmo", "complicado", "dificil", "difícil"
        ]
        
        # Desculpas quando necessário
        desculpas = [
            "desculpa", "me desculpe", "perdao", "perdão", "lamento",
            "sinto muito", "peço desculpas", "mil desculpas", "foi mal"
        ]
        
        # Contar elementos empáticos
        elementos_empatia = 0
        elementos_empatia += sum(1 for expr in expressoes_empatia if expr in texto_normalizado)
        elementos_empatia += sum(1 for lugar in colocar_lugar_cliente if lugar in texto_normalizado)
        elementos_empatia += sum(1 for rec in reconhecimento_dificuldades if rec in texto_normalizado)
        elementos_empatia += sum(1 for desc in desculpas if desc in texto_normalizado)
        
        if elementos_empatia >= 3:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Atendido",
                justificativa=f"Demonstrou empatia com múltiplas expressões ({elementos_empatia} elementos)."
            )
        elif elementos_empatia >= 1:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Atendido",
                justificativa=f"Demonstrou alguma empatia ({elementos_empatia} elementos), mas poderia ser mais expressiva."
            )
        else:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Atendido",
                justificativa="Não foram detectadas expressões de empatia no atendimento."
            )

## TRATOU COM CORDIALIDADE?
class CriterioCordialidade(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("2.3", "Tratou o cliente de forma educada e gentil")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        falas_atendente = self._get_falas_atendente(transcricao)
        
        if not falas_atendente:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Aplicável",
                justificativa="Não há falas do atendente."
            )
        
        texto_atendente = " ".join([fala for _, fala in falas_atendente])
        texto_normalizado = _normalize_text(texto_atendente)
        
        # Usar politeness pipeline se disponível
        politeness = _load_politeness_pipeline()
        if politeness is not None:
            try:
                resp = politeness(texto_atendente[:1000])  # Limitar texto
                if isinstance(resp, list) and resp:
                    label = str(resp[0].get("label", "")).lower()
                    score = float(resp[0].get("score", 0.0))
                    if ("polite" in label or "courteous" in label) and score >= 0.7:
                        return ResultadoCriterio(
                            criterio_id=self.criterio_id,
                            descricao=self.descricao,
                            status="Atendido",
                            justificativa=f"Modelo detectou cordialidade (score {score:.2f})."
                        )
            except Exception:
                pass
        
        # Expressões de cortesia básica
        cortesia_basica = [
            "por favor", "por gentileza", "se puder", "seria possivel", "seria possível",
            "obrigado", "obrigada", "muito obrigado", "muito obrigada", "agradeco", "agradeço"
        ]
        
        # Expressões de atenção ao cliente
        atencao_cliente = [
            "gostaria de saber", "gostaria de entender", "poderia me falar",
            "pode me explicar", "me conta", "me diz", "me ajuda", "vamos ver",
            "deixa eu verificar", "permita-me", "com licenca", "com licença"
        ]
        
        # Demonstração de entendimento
        demonstracao_entendimento = [
            "entendo", "compreendo", "percebo", "vejo", "certo", "sim",
            "claro", "perfeito", "otimo", "ótimo", "muito bem", "correto"
        ]
        
        # Tratamento respeitoso
        tratamento_respeitoso = [
            "senhor", "senhora", "sr", "sra", "prezado", "prezada",
            "cliente", "pessoa", "voce", "você" # (não usar "tu" que pode ser informal)
        ]
        
        # Contar elementos de cordialidade
        elementos_cordialidade = 0
        elementos_cordialidade += sum(1 for cort in cortesia_basica if cort in texto_normalizado)
        elementos_cordialidade += sum(1 for at in atencao_cliente if at in texto_normalizado)
        elementos_cordialidade += sum(1 for ent in demonstracao_entendimento if ent in texto_normalizado)
        elementos_cordialidade += sum(1 for resp in tratamento_respeitoso if resp in texto_normalizado)
        
        # Verificar se há indicadores de falta de cordialidade
        falta_cordialidade = [
            "nao posso", "não posso", "impossivel", "impossível", "nao da", "não dá",
            "nao tem como", "não tem como", "nem pensar", "esquece", "deixa pra la", "deixa pra lá"
        ]
        
        elementos_negativos = sum(1 for neg in falta_cordialidade if neg in texto_normalizado)
        
        if elementos_cordialidade >= 4 and elementos_negativos == 0:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Atendido",
                justificativa=f"Demonstrou cordialidade consistente ({elementos_cordialidade} elementos positivos)."
            )
        elif elementos_cordialidade >= 2 and elementos_negativos <= 1:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Atendido",
                justificativa=f"Demonstrou cordialidade básica ({elementos_cordialidade} elementos), mas poderia ser mais consistente."
            )
        else:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Atendido",
                justificativa="Cordialidade insuficiente ou presença de elementos negativos no tratamento."
            )

## LINGUAGEM CORRETA SEM GÍRIAS?
class CriterioLinguagemCorreta(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("2.4.1", "Conversou sem gírias, vícios de linguagem ou gerundismo")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        falas_atendente = self._get_falas_atendente(transcricao)
        
        if not falas_atendente:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Aplicável",
                justificativa="Não há falas do atendente."
            )
        
        texto_atendente = " ".join([fala for _, fala in falas_atendente])
        texto_normalizado = _normalize_text(texto_atendente)
        
        # Gírias e expressões informais
        girias = [
            "cara", "mano", "vei", "véi", "tipo assim", "saca", "tá ligado", "ta ligado",
            "massa", "maneiro", "da hora", "dá hora", "irado", "show", "top",
            "demais da conta", "bacana", "legal", "galera", "pessoal"
        ]
        
        # Gerundismo (estar + gerúndio)
        gerundismo = [
            "vou estar fazendo", "vou estar verificando", "vou estar checando",
            "vou estar mandando", "vou estar enviando", "estarei estando",
            "vai estar sendo", "estar sendo", "vou estar ligando"
        ]
        
        # Vícios de linguagem
        vicios_linguagem = [
            "eh tipo", "é tipo", "ai tipo", "aí tipo", "ne", "né", "tah", "tá",
            "entao assim", "então assim", "tipo que", "meio que", "eu acredito que",
            "eu acho que assim", "sabe como eh", "sabe como é"
        ]
        
        # Uso incorreto de pronomes
        pronomes_incorretos = [
            "para mim fazer", "para mim verificar", "para mim ver", "para mim ajudar",
            "de mim", "comigo mesmo", "para eu mesmo", "mim mesmo"
        ]
        
        # Erros de concordância
        concordancia = [
            "nos vai", "nós vai", "a gente vamos", "fazemos nos", "fazemos nós",
            "tem nos", "tem nós", "havia muitos pessoa", "existem muito"
        ]
        
        # Contar violações
        violacoes = []
        
        for giria in girias:
            if giria in texto_normalizado:
                violacoes.append(f"Gíria: '{giria}'")
        
        for gerund in gerundismo:
            if gerund in texto_normalizado:
                violacoes.append(f"Gerundismo: '{gerund}'")
        
        for vicio in vicios_linguagem:
            if vicio in texto_normalizado:
                violacoes.append(f"Vício de linguagem: '{vicio}'")
        
        for pronome in pronomes_incorretos:
            if pronome in texto_normalizado:
                violacoes.append(f"Pronome incorreto: '{pronome}'")
        
        for concord in concordancia:
            if concord in texto_normalizado:
                violacoes.append(f"Erro de concordância: '{concord}'")
        
        if len(violacoes) == 0:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Atendido",
                justificativa="Linguagem correta sem gírias ou vícios detectados."
            )
        elif len(violacoes) <= 2:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Atendido",
                justificativa=f"Poucos vícios de linguagem: {'; '.join(violacoes[:2])}"
            )
        else:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Atendido",
                justificativa=f"Múltiplos vícios de linguagem: {'; '.join(violacoes[:3])}"
            )

## DEMONSTROU ESCUTA ATIVA?
class CriterioEscutaAtiva(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("2.4.2", "Interagiu ouvindo o cliente atentamente sem interrupções")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        if not transcricao.transcript:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Aplicável",
                justificativa="Segmentos de transcrição não disponíveis."
            )
        
        falas_atendente = self._get_falas_atendente(transcricao)
        
        if not falas_atendente:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Aplicável",
                justificativa="Não há falas do atendente."
            )
        
        texto_atendente = " ".join([fala for _, fala in falas_atendente])
        texto_normalizado = _normalize_text(texto_atendente)
        
        # Indicadores de escuta ativa
        escuta_ativa = [
            "entendi", "entendo", "certo", "sim", "perfeito", "correto",
            "pode continuar", "continue", "me fale mais", "conte-me",
            "aha", "uhum", "sei", "compreendo", "percebo"
        ]
        
        # Paráfrases e resumos (indicam que estava ouvindo)
        parafrase = [
            "se entendi bem", "pelo que entendi", "ou seja", "entao voce", "então você",
            "resumindo", "em outras palavras", "voce esta dizendo", "você está dizendo",
            "deixa eu ver se entendi", "para confirmar", "recapitulando"
        ]
        
        # Perguntas de aprofundamento
        perguntas_aprofundamento = [
            "pode me explicar", "como assim", "por que", "quando", "onde",
            "me ajuda a entender", "gostaria de saber", "poderia detalhar",
            "conte-me mais sobre", "o que mais", "algo mais"
        ]
        
        # Indicadores de interrupção indevida
        interrupcoes = [
            "deixa eu falar", "perai", "pera aí", "calma", "espera",
            "nao precisa falar", "não precisa falar", "ja entendi", "já entendi",
            "sei sei", "ta bom ta bom", "está bom está bom", "chega"
        ]
        
        # Contar indicadores positivos
        elementos_escuta = 0
        elementos_escuta += sum(1 for esc in escuta_ativa if esc in texto_normalizado)
        elementos_escuta += sum(1 for par in parafrase if par in texto_normalizado)
        elementos_escuta += sum(1 for perg in perguntas_aprofundamento if perg in texto_normalizado)
        
        # Contar interrupções negativas
        interrupcoes_count = sum(1 for inter in interrupcoes if inter in texto_normalizado)
        
        # Analisar padrão de alternância na conversa
        segmentos_atendente = [i for i, seg in enumerate(transcricao.transcript) if seg.atendente]
        segmentos_cliente = [i for i, seg in enumerate(transcricao.transcript) if not seg.atendente]
        
        # Verificar se há muitas falas consecutivas do atendente (possível interrupção)
        falas_consecutivas = 0
        max_consecutivas = 0
        atual_consecutivas = 0
        
        for i, seg in enumerate(transcricao.transcript):
            if seg.atendente:
                atual_consecutivas += 1
                max_consecutivas = max(max_consecutivas, atual_consecutivas)
            else:
                atual_consecutivas = 0
        
        if elementos_escuta >= 3 and interrupcoes_count == 0 and max_consecutivas <= 3:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Atendido",
                justificativa=f"Demonstrou escuta ativa ({elementos_escuta} indicadores) sem interrupções indevidas."
            )
        elif elementos_escuta >= 1 and interrupcoes_count <= 1:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Atendido",
                justificativa=f"Alguma escuta ativa ({elementos_escuta} indicadores), mas poderia ser mais atento."
            )
        else:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Atendido",
                justificativa=f"Escuta inadequada com possíveis interrupções ({interrupcoes_count} interrupções)."
            )


# ===== Grupo 11: Critérios de Procedimento de Espera (Peso 5) =====

## SINALIZAÇÃO DE AUSÊNCIA SEM MUTE INDEVIDO?
class CriterioSinalizacaoAusencia(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("2.1.1", "Sinalizou ausência sem uso indevido do mute")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        falas_atendente = self._get_falas_atendente(transcricao)
        
        if not falas_atendente:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Aplicável",
                justificativa="Não há falas do atendente."
            )
        
        texto_atendente = " ".join([fala for _, fala in falas_atendente])
        texto_normalizado = _normalize_text(texto_atendente)
        
        # Sinalizações adequadas de ausência
        sinalizacoes_adequadas = [
            "vou verificar", "deixa eu verificar", "permita-me verificar", "aguarde um momento",
            "so um momento", "só um momento", "um minutinho", "vou consultar",
            "preciso verificar", "deixe-me consultar", "vou checar", "aguarde por favor",
            "momento por favor", "instante por favor", "deixa eu ver"
        ]
        
        # Avisos de espera
        avisos_espera = [
            "pode aguardar", "aguarde na linha", "nao desligue", "não desligue",
            "fica na linha", "permaneca na linha", "permaneça na linha",
            "ja volto", "já volto", "volto ja", "volto já", "em seguida retorno"
        ]
        
        # Indicadores de uso do mute (negativo)
        uso_mute_indevido = [
            "sumiu", "cadê você", "voce sumiu", "você sumiu", "alo", "alô",
            "esta ai", "está aí", "me escuta", "consegue me ouvir",
            "voltei", "estou de volta", "pode falar", "ja estou aqui", "já estou aqui"
        ]
        
        # Ausências longas sem aviso
        ausencias_longas = [
            "demorou", "muito tempo", "quanto tempo", "nossa que demora",
            "pensei que tinha caido", "pensei que tinha caído", "achei que desligou"
        ]
        
        tem_sinalizacao = any(sin in texto_normalizado for sin in sinalizacoes_adequadas)
        tem_aviso_espera = any(av in texto_normalizado for av in avisos_espera)
        tem_mute_indevido = any(mute in texto_normalizado for mute in uso_mute_indevido)
        tem_ausencia_longa = any(aus in texto_normalizado for aus in ausencias_longas)
        
        if tem_sinalizacao and tem_aviso_espera and not tem_mute_indevido:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Atendido",
                justificativa="Sinalizou adequadamente a necessidade de ausência com avisos apropriados."
            )
        elif tem_sinalizacao and not tem_mute_indevido and not tem_ausencia_longa:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Atendido",
                justificativa="Sinalizou ausência, mas poderia dar mais avisos ao cliente."
            )
        elif tem_mute_indevido or tem_ausencia_longa:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Atendido",
                justificativa="Uso indevido do mute ou ausências longas sem sinalização adequada."
            )
        else:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Atendido",
                justificativa="Não foram necessárias ausências durante o atendimento."
            )

## RETORNO A CADA MINUTO PARA POSICIONAR?
class CriterioRetornoPosicionamento(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("2.1.2", "Retornou a cada 1 minuto para posicionar o cliente")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        falas_atendente = self._get_falas_atendente(transcricao)
        
        if not falas_atendente:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Aplicável",
                justificativa="Não há falas do atendente."
            )
        
        texto_atendente = " ".join([fala for _, fala in falas_atendente])
        texto_normalizado = _normalize_text(texto_atendente)
        
        # Posicionamentos durante espera
        posicionamentos = [
            "ainda estou verificando", "continuo verificando", "estou consultando",
            "aguarde mais um pouco", "mais um momentinho", "ja estou finalizando", "já estou finalizando",
            "quase terminando", "falta pouco", "so mais um pouco", "só mais um pouco",
            "estou aqui", "continuo na linha", "nao desligue", "não desligue"
        ]
        
        # Retornos com informação
        retornos_informativos = [
            "voltando", "retornando", "encontrei", "consegui", "verificado",
            "consultei", "checado", "confirmado", "ja tenho", "já tenho",
            "aqui esta", "aqui está", "pronto", "terminei"
        ]
        
        # Indicadores de espera prolongada (contexto necessário)
        espera_prolongada = [
            "sistema lento", "demora", "carregando", "processando",
            "aguarde", "momento", "verificando", "consultando", "checando"
        ]
        
        tem_posicionamento = any(pos in texto_normalizado for pos in posicionamentos)
        tem_retorno_informativo = any(ret in texto_normalizado for ret in retornos_informativos)
        tem_contexto_espera = any(esp in texto_normalizado for esp in espera_prolongada)
        
        if tem_contexto_espera:
            if tem_posicionamento and tem_retorno_informativo:
                return ResultadoCriterio(
                    criterio_id=self.criterio_id,
                    descricao=self.descricao,
                    status="Atendido",
                    justificativa="Retornou para posicionar o cliente durante espera prolongada."
                )
            elif tem_posicionamento or tem_retorno_informativo:
                return ResultadoCriterio(
                    criterio_id=self.criterio_id,
                    descricao=self.descricao,
                    status="Não Atendido",
                    justificativa="Fez alguns posicionamentos, mas poderia ser mais frequente."
                )
            else:
                return ResultadoCriterio(
                    criterio_id=self.criterio_id,
                    descricao=self.descricao,
                    status="Não Atendido",
                    justificativa="Não retornou para posicionar cliente durante espera prolongada."
                )
        else:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Aplicável",
                justificativa="Não houve necessidade de espera prolongada no atendimento."
            )


# ===== Grupo 12: Critérios de Processos Básicos (Peso 5-16) =====

## CRIOU PESSOA DE CONTATO QUANDO NECESSÁRIO?
class CriterioCriouPessoaContatoProcessos(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("3.0.1", "Criou pessoa de contato quando necessário")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        falas_atendente = self._get_falas_atendente(transcricao)
        
        if not falas_atendente:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Aplicável",
                justificativa="Não há falas do atendente."
            )
        
        texto_atendente = " ".join([fala for _, fala in falas_atendente])
        texto_normalizado = _normalize_text(texto_atendente)
        
        # Contexto que indica necessidade de pessoa de contato
        contexto_necessario = [
            "nao eh o titular", "não é o titular", "outra pessoa", "responsavel", "responsável",
            "quem pode falar", "autorizado", "procuracao", "procuração", "representante",
            "parente", "familiar", "conjuge", "cônjuge", "filho", "filha", "pai", "mae", "mãe"
        ]
        
        # Ações de criação de pessoa de contato
        acoes_criacao = [
            "vou cadastrar", "cadastrando", "incluindo", "vou incluir",
            "criando pessoa", "nova pessoa", "adicionar contato", "incluir contato",
            "autorizar", "dar permissao", "dar permissão", "liberar acesso"
        ]
        
        # Coleta de dados da pessoa
        coleta_dados_pessoa = [
            "nome completo", "cpf", "rg", "documento", "data de nascimento",
            "parentesco", "relacao", "relação", "telefone", "endereco", "endereço"
        ]
        
        tem_contexto = any(ctx in texto_normalizado for ctx in contexto_necessario)
        tem_acao = any(acao in texto_normalizado for acao in acoes_criacao)
        tem_coleta = any(dado in texto_normalizado for dado in coleta_dados_pessoa)
        
        if tem_contexto:
            if tem_acao and tem_coleta:
                return ResultadoCriterio(
                    criterio_id=self.criterio_id,
                    descricao=self.descricao,
                    status="Atendido",
                    justificativa="Identificou necessidade e criou pessoa de contato adequadamente."
                )
            elif tem_acao:
                return ResultadoCriterio(
                    criterio_id=self.criterio_id,
                    descricao=self.descricao,
                    status="Não Atendido",
                    justificativa="Iniciou criação de pessoa de contato, mas processo incompleto."
                )
            else:
                return ResultadoCriterio(
                    criterio_id=self.criterio_id,
                    descricao=self.descricao,
                    status="Não Atendido",
                    justificativa="Não criou pessoa de contato quando necessário."
                )
        else:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Aplicável",
                justificativa="Não foi necessário criar pessoa de contato."
            )

## ANALISOU HISTÓRICO DE CONTATOS?
class CriterioAnaliseHistoricoContatos(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("3.1", "Analisou histórico de contato identificando necessidade do cliente")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        falas_atendente = self._get_falas_atendente(transcricao)
        
        if not falas_atendente:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Aplicável",
                justificativa="Não há falas do atendente."
            )
        
        texto_atendente = " ".join([fala for _, fala in falas_atendente])
        texto_normalizado = _normalize_text(texto_atendente)
        
        # Referências ao histórico
        referencias_historico = [
            "historico", "histórico", "ja ligou", "já ligou", "ultima ligacao", "última ligação",
            "contato anterior", "ligacao anterior", "ligação anterior", "ja entrou em contato", "já entrou em contato",
            "registro anterior", "solicitacao anterior", "solicitação anterior"
        ]
        
        # Análise do histórico
        analise_historico = [
            "vejo aqui que", "verifico que", "consta que", "aparece que",
            "pelo historico", "pelo histórico", "segundo o registro", "conforme historico", "conforme histórico",
            "ja teve", "já teve", "encontrei", "localizei", "identifiquei"
        ]
        
        # Interpretação da necessidade
        interpretacao_necessidade = [
            "entendo que", "percebo que", "vejo que precisa", "identifico que",
            "pela sua situacao", "pela sua situação", "pelo seu problema", "pela sua necessidade",
            "baseado no que", "considerando", "analisando"
        ]
        
        tem_referencia = any(ref in texto_normalizado for ref in referencias_historico)
        tem_analise = any(anal in texto_normalizado for anal in analise_historico)
        tem_interpretacao = any(inter in texto_normalizado for inter in interpretacao_necessidade)
        
        elementos_analise = sum([tem_referencia, tem_analise, tem_interpretacao])
        
        if elementos_analise >= 2:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Atendido",
                justificativa="Analisou histórico e interpretou corretamente a necessidade do cliente."
            )
        elif elementos_analise == 1:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Atendido",
                justificativa="Fez alguma análise do histórico, mas poderia ser mais completa."
            )
        else:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Atendido",
                justificativa="Não analisou adequadamente o histórico de contatos do cliente."
            )

## CATEGORIZAÇÃO CORRETA DE STs?
class CriterioCategorizacaoSTs(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("3.2.1", "Categorizou Service Tickets corretamente")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        falas_atendente = self._get_falas_atendente(transcricao)
        
        if not falas_atendente:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Aplicável",
                justificativa="Não há falas do atendente."
            )
        
        texto_atendente = " ".join([fala for _, fala in falas_atendente])
        texto_normalizado = _normalize_text(texto_atendente)
        
        # Contexto de abertura de ST
        contexto_st = [
            "service ticket", "st", "protocolo", "solicitacao", "solicitação",
            "chamado", "ticket", "abertura", "registrar", "abrir"
        ]
        
        # Tipos de ST mencionados
        tipos_st = [
            "demanda interna", "reclamacao", "reclamação", "pedido", "solicitacao", "solicitação",
            "categoria 1", "categoria 2", "categoria 3", "cat 1", "cat 2", "cat 3"
        ]
        
        # Processo de categorização
        processo_categorizacao = [
            "vou categorizar", "categorizando", "classificando", "tipo de", "categoria",
            "selecionar", "escolher categoria", "definir tipo", "classificar como"
        ]
        
        # SAP CRM mencionado
        sistema_sap = [
            "sap", "crm", "sistema", "tela", "campo", "selecionar no sistema"
        ]
        
        tem_contexto = any(ctx in texto_normalizado for ctx in contexto_st)
        tem_tipo = any(tipo in texto_normalizado for tipo in tipos_st)
        tem_processo = any(proc in texto_normalizado for proc in processo_categorizacao)
        tem_sistema = any(sap in texto_normalizado for sap in sistema_sap)
        
        if tem_contexto:
            elementos_categorizacao = sum([tem_tipo, tem_processo, tem_sistema])
            if elementos_categorizacao >= 2:
                return ResultadoCriterio(
                    criterio_id=self.criterio_id,
                    descricao=self.descricao,
                    status="Atendido",
                    justificativa="Categorizou adequadamente o Service Ticket com processo correto."
                )
            elif elementos_categorizacao == 1:
                return ResultadoCriterio(
                    criterio_id=self.criterio_id,
                    descricao=self.descricao,
                    status="Não Atendido",
                    justificativa="Iniciou categorização, mas processo incompleto ou impreciso."
                )
            else:
                return ResultadoCriterio(
                    criterio_id=self.criterio_id,
                    descricao=self.descricao,
                    status="Não Atendido",
                    justificativa="Não categorizou adequadamente o Service Ticket."
                )
        else:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Aplicável",
                justificativa="Não foi necessário abrir Service Ticket."
            )


# ===== Grupo 13: Critérios NCG Procedimentais Específicos (Peso 100) =====

## CADASTRO CORRETO DE DÉBITO AUTOMÁTICO?
class CriterioCadastroDebitoAutomatico(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("4.1.1", "Cadastrou débito automático corretamente")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        falas_atendente = self._get_falas_atendente(transcricao)
        
        if not falas_atendente:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Aplicável",
                justificativa="Não há falas do atendente."
            )
        
        texto_atendente = " ".join([fala for _, fala in falas_atendente])
        texto_normalizado = _normalize_text(texto_atendente)
        
        # Contexto de débito automático
        contexto_debito = [
            "debito automatico", "débito automático", "desconto automatico", "desconto automático",
            "debito em conta", "débito em conta", "conta corrente", "poupanca", "poupança"
        ]
        
        tem_contexto = any(ctx in texto_normalizado for ctx in contexto_debito)
        
        if not tem_contexto:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Aplicável",
                justificativa="Não houve solicitação de débito automático."
            )
        
        # Dados necessários para cadastro
        dados_necessarios = [
            "banco", "agencia", "agência", "conta", "numero da conta", "número da conta",
            "digito", "dígito", "cpf", "titular", "nome do titular"
        ]
        
        # Processo de cadastro
        processo_cadastro = [
            "vou cadastrar", "cadastrando", "registrando", "incluindo",
            "ativando", "configurando", "salvando", "confirmando"
        ]
        
        # Erros de cadastro
        erros_cadastro = [
            "erro no cadastro", "cadastrei errado", "dados incorretos", "informacao errada", "informação errada",
            "numero errado", "número errado", "banco errado", "agencia errada", "agência errada"
        ]
        
        # Confirmação final
        confirmacao_final = [
            "cadastrado", "ativado", "confirmado", "salvo", "registrado",
            "a partir de", "proxima conta", "próxima conta", "ja esta ativo", "já está ativo"
        ]
        
        tem_dados = any(dado in texto_normalizado for dado in dados_necessarios)
        tem_processo = any(proc in texto_normalizado for proc in processo_cadastro)
        tem_erro = any(erro in texto_normalizado for erro in erros_cadastro)
        tem_confirmacao = any(conf in texto_normalizado for conf in confirmacao_final)
        
        if tem_erro:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Atendido",
                justificativa="Admitiu erro no cadastro do débito automático."
            )
        elif tem_dados and tem_processo and tem_confirmacao:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Atendido",
                justificativa="Cadastrou débito automático com processo completo."
            )
        elif tem_processo:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Atendido",
                justificativa="Iniciou cadastro, mas processo pode estar incompleto."
            )
        else:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Atendido",
                justificativa="Não cadastrou adequadamente o débito automático."
            )

## INFORMOU PRAZOS CORRETAMENTE?
class CriterioInformacaoPrazos(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("4.1.3", "Informou prazos corretamente")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        falas_atendente = self._get_falas_atendente(transcricao)
        
        if not falas_atendente:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Aplicável",
                justificativa="Não há falas do atendente."
            )
        
        texto_atendente = " ".join([fala for _, fala in falas_atendente])
        texto_normalizado = _normalize_text(texto_atendente)
        
        # Contexto de prazos
        contexto_prazos = [
            "prazo", "dias", "semanas", "meses", "tempo", "demora",
            "quando", "ate quando", "até quando", "data", "periodo", "período"
        ]
        
        tem_contexto = any(ctx in texto_normalizado for ctx in contexto_prazos)
        
        if not tem_contexto:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Aplicável",
                justificativa="Não foi necessário informar prazos."
            )
        
        # Prazos específicos e corretos
        prazos_especificos = [
            "dias uteis", "dias úteis", "dias corridos", "72 horas", "48 horas", "24 horas",
            "1 dia", "2 dias", "3 dias", "5 dias", "7 dias", "10 dias",
            "ate 5 dias", "até 5 dias", "ate 10 dias", "até 10 dias"
        ]
        
        # Prazos vagos ou incorretos
        prazos_vagos = [
            "logo", "rapidinho", "em breve", "assim que possivel", "assim que possível",
            "nao sei quando", "não sei quando", "depende", "varia", "mais ou menos",
            "uns dias", "algumas semanas", "um tempo", "por ai", "por aí"
        ]
        
        # Condicionais adequadas
        condicionais = [
            "se tudo correr bem", "caso nao haja", "caso não haja", "dependendo",
            "conforme", "segundo", "de acordo com", "normalmente", "geralmente"
        ]
        
        tem_especifico = any(esp in texto_normalizado for esp in prazos_especificos)
        tem_vago = any(vago in texto_normalizado for vago in prazos_vagos)
        tem_condicional = any(cond in texto_normalizado for cond in condicionais)
        
        if tem_vago:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Atendido",
                justificativa="Informou prazos de forma vaga ou imprecisa."
            )
        elif tem_especifico:
            if tem_condicional:
                return ResultadoCriterio(
                    criterio_id=self.criterio_id,
                    descricao=self.descricao,
                    status="Atendido",
                    justificativa="Informou prazos específicos com condicionais adequadas."
                )
            else:
                return ResultadoCriterio(
                    criterio_id=self.criterio_id,
                    descricao=self.descricao,
                    status="Atendido",
                    justificativa="Informou prazos específicos."
                )
        else:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Atendido",
                justificativa="Não informou prazos específicos."
            )

## INFORMOU VALORES CORRETAMENTE?
class CriterioInformacaoValores(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("4.1.4", "Informou valores corretamente")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        falas_atendente = self._get_falas_atendente(transcricao)
        
        if not falas_atendente:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Aplicável",
                justificativa="Não há falas do atendente."
            )
        
        texto_atendente = " ".join([fala for _, fala in falas_atendente])
        texto_normalizado = _normalize_text(texto_atendente)
        
        # Contexto de valores
        contexto_valores = [
            "valor", "preco", "preço", "custo", "real", "reais", "centavo", "centavos",
            "conta", "fatura", "cobranca", "cobrança", "debito", "débito"
        ]
        
        tem_contexto = any(ctx in texto_normalizado for ctx in contexto_valores)
        
        if not tem_contexto:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Aplicável",
                justificativa="Não foi necessário informar valores."
            )
        
        # Valores específicos (padrões de valores em reais)
        import re
        padrao_valores = r'\d+[,.]?\d*\s*reais?|\d+[,.]?\d*\s*centavos?|r\$\s*\d+[,.]?\d*'
        tem_valor_especifico = bool(re.search(padrao_valores, texto_normalizado))
        
        # Valores imprecisos
        valores_imprecisos = [
            "mais ou menos", "aproximadamente", "por volta de", "uns", "cerca de",
            "nao sei o valor", "não sei o valor", "valor varia", "depende",
            "nao tenho certeza", "não tenho certeza", "acho que eh", "acho que é"
        ]
        
        # Erros de valor admitidos
        erros_valor = [
            "valor errado", "preco errado", "preço errado", "me enganei", "corrigi",
            "na verdade eh", "na verdade é", "desculpa", "erro meu", "confundi"
        ]
        
        # Confirmação de valores
        confirmacao_valores = [
            "confirma", "esta correto", "está correto", "eh isso mesmo", "é isso mesmo",
            "confere", "bate", "correto", "exato", "certinho"
        ]
        
        tem_impreciso = any(imp in texto_normalizado for imp in valores_imprecisos)
        tem_erro = any(erro in texto_normalizado for erro in erros_valor)
        tem_confirmacao = any(conf in texto_normalizado for conf in confirmacao_valores)
        
        if tem_erro:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Atendido",
                justificativa="Admitiu erro na informação de valores."
            )
        elif tem_impreciso:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Atendido",
                justificativa="Informou valores de forma imprecisa."
            )
        elif tem_valor_especifico:
            if tem_confirmacao:
                return ResultadoCriterio(
                    criterio_id=self.criterio_id,
                    descricao=self.descricao,
                    status="Atendido",
                    justificativa="Informou valores específicos com confirmação."
                )
            else:
                return ResultadoCriterio(
                    criterio_id=self.criterio_id,
                    descricao=self.descricao,
                    status="Atendido",
                    justificativa="Informou valores específicos."
                )
        else:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Atendido",
                justificativa="Não informou valores específicos quando necessário."
            )


# ===== Grupo 14: Critérios Finais Críticos (Peso 100) =====

## OFERTAS DE DÉBITO AUTOMÁTICO?
class CriterioOfertaDebitoAutomatico(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("3.4.1", "Ofertou débito automático")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        falas_atendente = self._get_falas_atendente(transcricao)
        
        if not falas_atendente:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Aplicável",
                justificativa="Não há falas do atendente."
            )
        
        texto_atendente = " ".join([fala for _, fala in falas_atendente])
        texto_normalizado = _normalize_text(texto_atendente)
        
        # Ofertas de débito automático
        ofertas_debito = [
            "gostaria de", "tem interesse", "quer cadastrar", "podemos cadastrar",
            "debito automatico", "débito automático", "desconto em conta", "desconto automatico", "desconto automático",
            "facilita", "mais pratico", "mais prático", "nao precisa", "não precisa",
            "automatico", "automático", "direto na conta"
        ]
        
        # Benefícios explicados
        beneficios = [
            "nao atrasa", "não atrasa", "praticidade", "comodidade", "facilidade",
            "sem preocupacao", "sem preocupação", "automático", "garantido",
            "nao esquece", "não esquece", "pontualidade"
        ]
        
        tem_oferta = any(of in texto_normalizado for of in ofertas_debito)
        tem_beneficio = any(ben in texto_normalizado for ben in beneficios)
        
        if tem_oferta:
            if tem_beneficio:
                return ResultadoCriterio(
                    criterio_id=self.criterio_id,
                    descricao=self.descricao,
                    status="Atendido",
                    justificativa="Ofertou débito automático explicando benefícios."
                )
            else:
                return ResultadoCriterio(
                    criterio_id=self.criterio_id,
                    descricao=self.descricao,
                    status="Não Atendido",
                    justificativa="Ofertou débito automático, mas sem explicar benefícios."
                )
        else:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Atendido",
                justificativa="Não ofertou débito automático como oportunidade de negócio."
            )

## OFERTAS DE CONTA POR EMAIL?
class CriterioOfertaContaEmail(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("3.4.2", "Ofertou conta por e-mail")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        falas_atendente = self._get_falas_atendente(transcricao)
        
        if not falas_atendente:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Aplicável",
                justificativa="Não há falas do atendente."
            )
        
        texto_atendente = " ".join([fala for _, fala in falas_atendente])
        texto_normalizado = _normalize_text(texto_atendente)
        
        # Ofertas de e-mail
        ofertas_email = [
            "conta por email", "fatura por email", "receber por email",
            "enviar por email", "digital", "eletronico", "eletrônico",
            "nao precisa papel", "não precisa papel", "meio ambiente",
            "sustentavel", "sustentável", "economico", "econômico"
        ]
        
        # Benefícios do e-mail
        beneficios_email = [
            "mais rapido", "mais rápido", "instantaneo", "instantâneo",
            "nao perde", "não perde", "sempre chega", "pratico", "prático",
            "ecologico", "ecológico", "verde", "sustentabilidade"
        ]
        
        tem_oferta = any(of in texto_normalizado for of in ofertas_email)
        tem_beneficio = any(ben in texto_normalizado for ben in beneficios_email)
        
        if tem_oferta:
            if tem_beneficio:
                return ResultadoCriterio(
                    criterio_id=self.criterio_id,
                    descricao=self.descricao,
                    status="Atendido",
                    justificativa="Ofertou conta por e-mail explicando benefícios."
                )
            else:
                return ResultadoCriterio(
                    criterio_id=self.criterio_id,
                    descricao=self.descricao,
                    status="Não Atendido",
                    justificativa="Ofertou conta por e-mail, mas sem explicar benefícios."
                )
        else:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Atendido",
                justificativa="Não ofertou conta por e-mail como oportunidade."
            )

## FOMENTOU USO DO COMGÁS VIRTUAL?
class CriterioFomentoComgasVirtual(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("3.4.3", "Ensinou/fomentou utilização do Comgás Virtual")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        falas_atendente = self._get_falas_atendente(transcricao)
        
        if not falas_atendente:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Aplicável",
                justificativa="Não há falas do atendente."
            )
        
        texto_atendente = " ".join([fala for _, fala in falas_atendente])
        texto_normalizado = _normalize_text(texto_atendente)
        
        # Menções ao Comgás Virtual
        mencoes_virtual = [
            "comgas virtual", "site", "portal", "online", "internet",
            "app", "aplicativo", "digital", "virtual", "www"
        ]
        
        # Ensino/fomento
        ensino_fomento = [
            "pode acessar", "consegue ver", "la voce", "lá você", "tem como",
            "eh possivel", "é possível", "recomendo", "sugiro", "aconselho",
            "melhor usar", "mais facil", "mais fácil", "pratico", "prático"
        ]
        
        # Funcionalidades explicadas
        funcionalidades = [
            "ver conta", "consultar", "baixar", "imprimir", "historico", "histórico",
            "segunda via", "debito automatico", "débito automático", "servicos", "serviços"
        ]
        
        tem_mencao = any(men in texto_normalizado for men in mencoes_virtual)
        tem_ensino = any(ens in texto_normalizado for ens in ensino_fomento)
        tem_funcionalidade = any(func in texto_normalizado for func in funcionalidades)
        
        if tem_mencao:
            elementos = sum([tem_ensino, tem_funcionalidade])
            if elementos >= 2:
                return ResultadoCriterio(
                    criterio_id=self.criterio_id,
                    descricao=self.descricao,
                    status="Atendido",
                    justificativa="Fomentou uso do Comgás Virtual explicando funcionalidades."
                )
            elif elementos == 1:
                return ResultadoCriterio(
                    criterio_id=self.criterio_id,
                    descricao=self.descricao,
                    status="Não Atendido",
                    justificativa="Mencionou Comgás Virtual, mas explicação incompleta."
                )
            else:
                return ResultadoCriterio(
                    criterio_id=self.criterio_id,
                    descricao=self.descricao,
                    status="Não Atendido",
                    justificativa="Mencionou Comgás Virtual apenas superficialmente."
                )
        else:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Atendido",
                justificativa="Não fomentou o uso do Comgás Virtual."
            )


# ===== Grupo 15: Critérios NCG Parcelamento (Peso 100) =====

## CADASTRO CORRETO DE FATURA POR EMAIL?
class CriterioCadastroFaturaEmail(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("4.1.2", "Cadastrou fatura por e-mail corretamente")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        falas_atendente = self._get_falas_atendente(transcricao)
        
        if not falas_atendente:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Aplicável",
                justificativa="Não há falas do atendente."
            )
        
        texto_atendente = " ".join([fala for _, fala in falas_atendente])
        texto_normalizado = _normalize_text(texto_atendente)
        
        # Contexto de e-mail
        contexto_email = [
            "fatura por email", "conta por email", "email", "e-mail", "eletronico", "eletrônico",
            "digital", "envio por email", "receber por email"
        ]
        
        tem_contexto = any(ctx in texto_normalizado for ctx in contexto_email)
        
        if not tem_contexto:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Aplicável",
                justificativa="Não houve solicitação de fatura por e-mail."
            )
        
        # Validação do e-mail
        validacao_email = [
            "email correto", "e-mail correto", "confirma o email", "confirma o e-mail",
            "validar email", "validar e-mail", "verificar email", "verificar e-mail",
            "@ ", "arroba", "ponto com"
        ]
        
        # Processo de cadastro
        processo_cadastro = [
            "cadastrando", "registrando", "incluindo", "ativando",
            "configurando email", "configurando e-mail", "salvando"
        ]
        
        # Erros no cadastro
        erros_cadastro = [
            "email errado", "e-mail errado", "cadastrei errado", "digitei errado",
            "email incorreto", "e-mail incorreto", "endereco errado", "endereço errado"
        ]
        
        # Confirmação
        confirmacao = [
            "cadastrado", "ativado", "confirmado", "registrado",
            "proxima conta", "próxima conta", "ja vai receber", "já vai receber"
        ]
        
        tem_validacao = any(val in texto_normalizado for val in validacao_email)
        tem_processo = any(proc in texto_normalizado for proc in processo_cadastro)
        tem_erro = any(erro in texto_normalizado for erro in erros_cadastro)
        tem_confirmacao = any(conf in texto_normalizado for conf in confirmacao)
        
        if tem_erro:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Atendido",
                justificativa="Admitiu erro no cadastro da fatura por e-mail."
            )
        elif tem_validacao and tem_processo and tem_confirmacao:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Atendido",
                justificativa="Cadastrou fatura por e-mail com validação e confirmação."
            )
        elif tem_processo:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Atendido",
                justificativa="Iniciou cadastro, mas processo pode estar incompleto."
            )
        else:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Atendido",
                justificativa="Não cadastrou adequadamente a fatura por e-mail."
            )

## ABERTURA/CLASSIFICAÇÃO DE OS?
class CriterioAberturaClassificacaoOS(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("4.4", "Abertura/Classificação de Ordem de Serviço")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        falas_atendente = self._get_falas_atendente(transcricao)
        
        if not falas_atendente:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Aplicável",
                justificativa="Não há falas do atendente."
            )
        
        texto_atendente = " ".join([fala for _, fala in falas_atendente])
        texto_normalizado = _normalize_text(texto_atendente)
        
        # Contexto de OS
        contexto_os = [
            "ordem de servico", "ordem de serviço", "os", "numero da os", "número da os",
            "servico tecnico", "serviço técnico", "tecnico", "técnico", "visita",
            "agendamento", "instalacao", "instalação", "reparo", "manutencao", "manutenção"
        ]
        
        tem_contexto = any(ctx in texto_normalizado for ctx in contexto_os)
        
        if not tem_contexto:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Aplicável",
                justificativa="Não foi necessário abrir Ordem de Serviço."
            )
        
        # Processo de abertura
        abertura_os = [
            "abrindo os", "gerando os", "criando os", "solicitando",
            "agendando", "programando", "incluindo", "cadastrando"
        ]
        
        # Classificação adequada
        classificacao = [
            "tipo de servico", "tipo de serviço", "categoria", "classificacao", "classificação",
            "urgencia", "urgência", "prioridade", "emergencia", "emergência"
        ]
        
        # Número da OS gerado
        numero_os = [
            "numero", "número", "protocolo", "codigo", "código",
            "os numero", "os número", "gerou", "criou"
        ]
        
        tem_abertura = any(ab in texto_normalizado for ab in abertura_os)
        tem_classificacao = any(cl in texto_normalizado for cl in classificacao)
        tem_numero = any(num in texto_normalizado for num in numero_os)
        
        elementos = sum([tem_abertura, tem_classificacao, tem_numero])
        
        if elementos >= 2:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Atendido",
                justificativa="Abriu e classificou adequadamente a Ordem de Serviço."
            )
        elif elementos == 1:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Atendido",
                justificativa="Processo de abertura/classificação incompleto."
            )
        else:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Atendido",
                justificativa="Não abriu ou classificou adequadamente a OS."
            )

## SALVOU E GEROU OS COM NÚMERO?
class CriterioSalvouGerouOS(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("4.4.1", "Salvou e gerou a OS com o número")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        falas_atendente = self._get_falas_atendente(transcricao)
        
        if not falas_atendente:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Aplicável",
                justificativa="Não há falas do atendente."
            )
        
        texto_atendente = " ".join([fala for _, fala in falas_atendente])
        texto_normalizado = _normalize_text(texto_atendente)
        
        # Contexto de OS
        contexto_os = [
            "ordem de servico", "ordem de serviço", "os", "servico", "serviço"
        ]
        
        tem_contexto = any(ctx in texto_normalizado for ctx in contexto_os)
        
        if not tem_contexto:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Aplicável",
                justificativa="Não foi necessário gerar OS."
            )
        
        # Ações de salvamento
        salvamento = [
            "salvei", "salvando", "salvou", "confirmei", "confirmando",
            "finalizei", "finalizando", "concluiu", "concluindo"
        ]
        
        # Geração com número
        geracao_numero = [
            "gerou", "criou", "numero", "número", "protocolo",
            "os numero", "os número", "codigo", "código", "id"
        ]
        
        # Informação ao cliente
        informacao_cliente = [
            "numero eh", "número é", "protocolo eh", "protocolo é",
            "anote", "guarde", "seu numero", "seu número"
        ]
        
        tem_salvamento = any(salv in texto_normalizado for salv in salvamento)
        tem_geracao = any(ger in texto_normalizado for ger in geracao_numero)
        tem_informacao = any(inf in texto_normalizado for inf in informacao_cliente)
        
        if tem_salvamento and tem_geracao and tem_informacao:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Atendido",
                justificativa="Salvou, gerou OS com número e informou ao cliente."
            )
        elif tem_geracao:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Atendido",
                justificativa="Gerou OS com número, mas processo pode estar incompleto."
            )
        else:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Atendido",
                justificativa="Não salvou e gerou adequadamente a OS com número."
            )

## PROCEDIMENTO COMPLETO/CORRETO AO CLIENTE?
class CriterioProcedimentoCompletoCorreto(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("4.8", "Passou procedimento completo/correto ao cliente")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        falas_atendente = self._get_falas_atendente(transcricao)
        
        if not falas_atendente:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Aplicável",
                justificativa="Não há falas do atendente."
            )
        
        texto_atendente = " ".join([fala for _, fala in falas_atendente])
        texto_normalizado = _normalize_text(texto_atendente)
        
        # Procedimentos mencionados
        contexto_procedimento = [
            "procedimento", "processo", "passo", "etapa", "orientacao", "orientação",
            "instrucao", "instrução", "como fazer", "precisa fazer", "deve fazer"
        ]
        
        tem_contexto = any(ctx in texto_normalizado for ctx in contexto_procedimento)
        
        if not tem_contexto:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Aplicável",
                justificativa="Não foi necessário explicar procedimentos."
            )
        
        # Explicação completa
        explicacao_completa = [
            "primeiro", "segundo", "terceiro", "depois", "em seguida",
            "por ultimo", "por último", "passo a passo", "detalhe",
            "completo", "tudo que precisa", "todas as etapas"
        ]
        
        # Verificação de entendimento
        verificacao_entendimento = [
            "entendeu", "ficou claro", "alguma duvida", "alguma dúvida",
            "conseguiu entender", "esta claro", "está claro", "compreendeu"
        ]
        
        # Procedimentos incompletos/incorretos
        procedimentos_inadequados = [
            "nao sei bem", "não sei bem", "acho que eh", "acho que é",
            "mais ou menos", "basicamente", "resumindo", "enfim",
            "esqueci", "pulei", "nao lembro", "não lembro"
        ]
        
        tem_explicacao = any(exp in texto_normalizado for exp in explicacao_completa)
        tem_verificacao = any(ver in texto_normalizado for ver in verificacao_entendimento)
        tem_inadequado = any(inad in texto_normalizado for inad in procedimentos_inadequados)
        
        if tem_inadequado:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Atendido",
                justificativa="Passou procedimento incompleto ou incorreto ao cliente."
            )
        elif tem_explicacao and tem_verificacao:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Atendido",
                justificativa="Passou procedimento completo e verificou entendimento."
            )
        elif tem_explicacao or tem_verificacao:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Atendido",
                justificativa="Explicou procedimento, mas poderia ser mais completo."
            )
        else:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Atendido",
                justificativa="Não passou procedimento adequadamente ao cliente."
            )


# ===== Grupo 16: Critérios Análise de Parcelamento (Peso 100) =====

## ANÁLISE DE PARCELAMENTO GERAL?
class CriterioAnaliseParcelamento(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("4.9", "Análise de Parcelamento")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        falas_atendente = self._get_falas_atendente(transcricao)
        
        if not falas_atendente:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Aplicável",
                justificativa="Não há falas do atendente."
            )
        
        texto_atendente = " ".join([fala for _, fala in falas_atendente])
        texto_normalizado = _normalize_text(texto_atendente)
        
        # Contexto de parcelamento
        contexto_parcelamento = [
            "parcelamento", "parcelar", "parcela", "parcelas", "dividir",
            "acordo", "negociacao", "negociação", "debito", "débito"
        ]
        
        tem_contexto = any(ctx in texto_normalizado for ctx in contexto_parcelamento)
        
        if not tem_contexto:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Aplicável",
                justificativa="Não foi solicitado parcelamento."
            )
        
        # Análise adequada
        analise_adequada = [
            "vou verificar", "vou analisar", "checando", "consultando",
            "verificando elegibilidade", "verificando possibilidade",
            "regras", "criterios", "critérios", "condicoes", "condições"
        ]
        
        # Verificações necessárias
        verificacoes = [
            "segmento", "status", "situacao", "situação", "instalacao", "instalação",
            "ligado", "desligado", "pendencia", "pendência", "debito", "débito"
        ]
        
        # Erros na análise
        erros_analise = [
            "nao verifiquei", "não verifiquei", "esqueci de", "pulei",
            "nao checei", "não checei", "analisei errado", "erro na analise", "erro na análise"
        ]
        
        tem_analise = any(anal in texto_normalizado for anal in analise_adequada)
        tem_verificacao = any(ver in texto_normalizado for ver in verificacoes)
        tem_erro = any(erro in texto_normalizado for erro in erros_analise)
        
        if tem_erro:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Atendido",
                justificativa="Admitiu erro na análise de parcelamento."
            )
        elif tem_analise and tem_verificacao:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Atendido",
                justificativa="Realizou análise adequada de parcelamento."
            )
        elif tem_analise or tem_verificacao:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Atendido",
                justificativa="Análise incompleta de parcelamento."
            )
        else:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Atendido",
                justificativa="Não realizou análise adequada de parcelamento."
            )

## SEGUIU REGRAS DE PARCELAMENTO?
class CriterioRegrasParcelamento(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("4.9.1", "Seguiu corretamente as regras para parcelamento")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        falas_atendente = self._get_falas_atendente(transcricao)
        
        if not falas_atendente:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Aplicável",
                justificativa="Não há falas do atendente."
            )
        
        texto_atendente = " ".join([fala for _, fala in falas_atendente])
        texto_normalizado = _normalize_text(texto_atendente)
        
        # Contexto de parcelamento
        contexto_parcelamento = [
            "parcelamento", "parcelar", "regras", "criterios", "critérios"
        ]
        
        tem_contexto = any(ctx in texto_normalizado for ctx in contexto_parcelamento)
        
        if not tem_contexto:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Aplicável",
                justificativa="Não foi aplicado parcelamento."
            )
        
        # Regras mencionadas
        regras_mencionadas = [
            "conforme regra", "segundo criterio", "segundo critério", "politica", "política",
            "normativa", "procedimento", "orientacao", "orientação", "sistema permite",
            "valor minimo", "valor mínimo", "maximo", "máximo", "limite"
        ]
        
        # Violações de regras
        violacoes_regras = [
            "fiz diferente", "nao segui", "não segui", "quebrei regra", "excepcao", "exceção",
            "jeitinho", "favor especial", "dessa vez", "so dessa vez", "só dessa vez"
        ]
        
        # Verificação de elegibilidade
        verificacao_elegibilidade = [
            "elegivel", "elegível", "pode parcelar", "atende requisitos",
            "cumpre criterios", "cumpre critérios", "dentro das regras"
        ]
        
        tem_regras = any(regra in texto_normalizado for regra in regras_mencionadas)
        tem_violacao = any(viol in texto_normalizado for viol in violacoes_regras)
        tem_verificacao = any(ver in texto_normalizado for ver in verificacao_elegibilidade)
        
        if tem_violacao:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Atendido",
                justificativa="Não seguiu corretamente as regras de parcelamento."
            )
        elif tem_regras and tem_verificacao:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Atendido",
                justificativa="Seguiu adequadamente as regras de parcelamento."
            )
        elif tem_regras or tem_verificacao:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Atendido",
                justificativa="Mencionou regras, mas verificação incompleta."
            )
        else:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Atendido",
                justificativa="Não mencionou ou seguiu regras de parcelamento."
            )

## VERIFICOU SEGMENTO DO CLIENTE?
class CriterioVerificacaoSegmento(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("4.9.2", "Verificou corretamente o segmento do cliente")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        falas_atendente = self._get_falas_atendente(transcricao)
        
        if not falas_atendente:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Aplicável",
                justificativa="Não há falas do atendente."
            )
        
        texto_atendente = " ".join([fala for _, fala in falas_atendente])
        texto_normalizado = _normalize_text(texto_atendente)
        
        # Contexto de segmento
        contexto_segmento = [
            "segmento", "categoria", "tipo de cliente", "classificacao", "classificação",
            "residencial", "comercial", "industrial", "publico", "público"
        ]
        
        # Verificação de segmento
        verificacao_segmento = [
            "vou verificar o segmento", "checando segmento", "consultando categoria",
            "cliente eh", "cliente é", "segmento eh", "segmento é", "categoria eh", "categoria é"
        ]
        
        # Erros na verificação
        erros_verificacao = [
            "segmento errado", "categoria errada", "nao verifiquei", "não verifiquei",
            "esqueci do segmento", "confundi segmento"
        ]
        
        tem_contexto = any(ctx in texto_normalizado for ctx in contexto_segmento)
        tem_verificacao = any(ver in texto_normalizado for ver in verificacao_segmento)
        tem_erro = any(erro in texto_normalizado for erro in erros_verificacao)
        
        if not tem_contexto:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Aplicável",
                justificativa="Não foi necessário verificar segmento."
            )
        
        if tem_erro:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Atendido",
                justificativa="Admitiu erro na verificação do segmento."
            )
        elif tem_verificacao:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Atendido",
                justificativa="Verificou corretamente o segmento do cliente."
            )
        elif tem_contexto:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Atendido",
                justificativa="Mencionou segmento, mas verificação incompleta."
            )
        else:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Atendido",
                justificativa="Não verificou o segmento do cliente."
            )

## VERIFICOU STATUS DA INSTALAÇÃO?
class CriterioStatusInstalacao(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("4.9.3", "Verificou status da instalação (ligado/desligado)")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        falas_atendente = self._get_falas_atendente(transcricao)
        
        if not falas_atendente:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Aplicável",
                justificativa="Não há falas do atendente."
            )
        
        texto_atendente = " ".join([fala for _, fala in falas_atendente])
        texto_normalizado = _normalize_text(texto_atendente)
        
        # Status de instalação
        status_instalacao = [
            "ligado", "desligado", "ativo", "inativo", "conectado", "desconectado",
            "suspenso", "cortado", "bloqueado", "liberado", "funcionando"
        ]
        
        # Verificação de status
        verificacao_status = [
            "vou verificar o status", "checando status", "consultando situacao", "consultando situação",
            "instalacao esta", "instalação está", "gas esta", "gás está", "status eh", "status é"
        ]
        
        # Contexto de parcelamento (só faz sentido se está analisando parcelamento)
        contexto_parcelamento = [
            "parcelamento", "parcelar", "acordo", "debito", "débito"
        ]
        
        tem_status = any(st in texto_normalizado for st in status_instalacao)
        tem_verificacao = any(ver in texto_normalizado for ver in verificacao_status)
        tem_contexto = any(ctx in texto_normalizado for ctx in contexto_parcelamento)
        
        if not tem_contexto:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Aplicável",
                justificativa="Não foi necessário verificar status para parcelamento."
            )
        
        if tem_verificacao and tem_status:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Atendido",
                justificativa="Verificou adequadamente o status da instalação."
            )
        elif tem_status:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Atendido",
                justificativa="Mencionou status, mas verificação incompleta."
            )
        else:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Atendido",
                justificativa="Não verificou o status da instalação para parcelamento."
            )


# ===== Grupo 17: Critérios Parcelamento Efetivado (Peso 100) =====

## PARCELAMENTO EFETIVADO GERAL?
class CriterioParcelamentoEfetivado(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("4.10", "Parcelamento efetivado")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        falas_atendente = self._get_falas_atendente(transcricao)
        
        if not falas_atendente:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Aplicável",
                justificativa="Não há falas do atendente."
            )
        
        texto_atendente = " ".join([fala for _, fala in falas_atendente])
        texto_normalizado = _normalize_text(texto_atendente)
        
        # Contexto de parcelamento efetivado
        contexto_efetivado = [
            "parcelamento efetivado", "acordo feito", "parcelamento confirmado",
            "dividimos", "parcelamos", "acordo firmado", "confirmado"
        ]
        
        tem_contexto = any(ctx in texto_normalizado for ctx in contexto_efetivado)
        
        if not tem_contexto:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Aplicável",
                justificativa="Não foi efetivado parcelamento."
            )
        
        # Informações obrigatórias mencionadas
        informacoes_obrigatorias = [
            "valor total", "parcelas", "quantidade", "cada parcela",
            "forma de cobranca", "forma de cobrança", "proxima conta", "próxima conta",
            "nao pode cancelar", "não pode cancelar", "confirma"
        ]
        
        elementos_presentes = sum(1 for info in informacoes_obrigatorias if info in texto_normalizado)
        
        if elementos_presentes >= 4:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Atendido",
                justificativa="Parcelamento efetivado com informações adequadas."
            )
        elif elementos_presentes >= 2:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Atendido",
                justificativa="Parcelamento efetivado, mas informações incompletas."
            )
        else:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Atendido",
                justificativa="Parcelamento efetivado sem informações obrigatórias."
            )

## INFORMOU VALOR TOTAL DO DÉBITO?
class CriterioValorTotalDebito(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("4.10.1", "Informou valor total do débito a ser parcelado")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        falas_atendente = self._get_falas_atendente(transcricao)
        
        if not falas_atendente:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Aplicável",
                justificativa="Não há falas do atendente."
            )
        
        texto_atendente = " ".join([fala for _, fala in falas_atendente])
        texto_normalizado = _normalize_text(texto_atendente)
        
        # Contexto de parcelamento
        contexto_parcelamento = ["parcelamento", "parcelar", "acordo"]
        tem_contexto = any(ctx in texto_normalizado for ctx in contexto_parcelamento)
        
        if not tem_contexto:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Aplicável",
                justificativa="Não houve parcelamento."
            )
        
        # Valor total mencionado
        valor_total = [
            "valor total", "total do debito", "total do débito", "valor completo",
            "soma total", "debito total", "débito total", "total a ser parcelado"
        ]
        
        # Padrão de valores em reais
        import re
        padrao_valores = r'\d+[,.]?\d*\s*reais?|r\$\s*\d+[,.]?\d*'
        tem_valor_numerico = bool(re.search(padrao_valores, texto_normalizado))
        tem_valor_total = any(vt in texto_normalizado for vt in valor_total)
        
        if tem_valor_total and tem_valor_numerico:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Atendido",
                justificativa="Informou adequadamente o valor total do débito."
            )
        elif tem_valor_total or tem_valor_numerico:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Atendido",
                justificativa="Mencionou valor, mas informação incompleta."
            )
        else:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Atendido",
                justificativa="Não informou o valor total do débito a ser parcelado."
            )

## INFORMOU QUAIS CONTAS FORAM PARCELADAS?
class CriterioContasParceladas(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("4.10.2", "Informou quais contas foram parceladas")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        falas_atendente = self._get_falas_atendente(transcricao)
        
        if not falas_atendente:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Aplicável",
                justificativa="Não há falas do atendente."
            )
        
        texto_atendente = " ".join([fala for _, fala in falas_atendente])
        texto_normalizado = _normalize_text(texto_atendente)
        
        # Contexto de parcelamento
        contexto_parcelamento = ["parcelamento", "parcelar", "acordo"]
        tem_contexto = any(ctx in texto_normalizado for ctx in contexto_parcelamento)
        
        if not tem_contexto:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Aplicável",
                justificativa="Não houve parcelamento."
            )
        
        # Especificação das contas
        contas_especificas = [
            "conta de", "fatura de", "mes de", "mês de", "periodo de", "período de",
            "janeiro", "fevereiro", "marco", "março", "abril", "maio", "junho",
            "julho", "agosto", "setembro", "outubro", "novembro", "dezembro",
            "vencimento", "referencia", "referência"
        ]
        
        # Menção a múltiplas contas
        multiplas_contas = [
            "todas as contas", "contas em aberto", "faturas pendentes",
            "debitos em atraso", "débitos em atraso", "contas atrasadas"
        ]
        
        tem_especifica = any(conta in texto_normalizado for conta in contas_especificas)
        tem_multiplas = any(mult in texto_normalizado for mult in multiplas_contas)
        
        if tem_especifica:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Atendido",
                justificativa="Especificou adequadamente as contas parceladas."
            )
        elif tem_multiplas:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Atendido",
                justificativa="Mencionou contas de forma geral, mas sem especificar."
            )
        else:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Atendido",
                justificativa="Não informou quais contas foram parceladas."
            )

## INFORMOU QUANTIDADE DE PARCELAS?
class CriterioQuantidadeParcelas(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("4.10.3", "Informou a quantidade de parcelas")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        falas_atendente = self._get_falas_atendente(transcricao)
        
        if not falas_atendente:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Aplicável",
                justificativa="Não há falas do atendente."
            )
        
        texto_atendente = " ".join([fala for _, fala in falas_atendente])
        texto_normalizado = _normalize_text(texto_atendente)
        
        # Contexto de parcelamento
        contexto_parcelamento = ["parcelamento", "parcelar", "acordo"]
        tem_contexto = any(ctx in texto_normalizado for ctx in contexto_parcelamento)
        
        if not tem_contexto:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Aplicável",
                justificativa="Não houve parcelamento."
            )
        
        # Quantidade específica de parcelas
        import re
        padrao_parcelas = r'\d+\s*parcelas?|\d+x|em\s+\d+|dividido\s+em\s+\d+'
        tem_quantidade = bool(re.search(padrao_parcelas, texto_normalizado))
        
        # Menções a parcelas
        mencoes_parcelas = [
            "parcelas", "vezes", "divisao", "divisão", "quantidade"
        ]
        
        tem_mencao = any(men in texto_normalizado for men in mencoes_parcelas)
        
        if tem_quantidade:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Atendido",
                justificativa="Informou adequadamente a quantidade de parcelas."
            )
        elif tem_mencao:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Atendido",
                justificativa="Mencionou parcelas, mas sem especificar quantidade."
            )
        else:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Atendido",
                justificativa="Não informou a quantidade de parcelas."
            )

## INFORMOU VALOR DE CADA PARCELA?
class CriterioValorCadaParcela(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("4.10.4", "Informou o valor de cada parcela")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        falas_atendente = self._get_falas_atendente(transcricao)
        
        if not falas_atendente:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Aplicável",
                justificativa="Não há falas do atendente."
            )
        
        texto_atendente = " ".join([fala for _, fala in falas_atendente])
        texto_normalizado = _normalize_text(texto_atendente)
        
        # Contexto de parcelamento
        contexto_parcelamento = ["parcelamento", "parcelar", "acordo"]
        tem_contexto = any(ctx in texto_normalizado for ctx in contexto_parcelamento)
        
        if not tem_contexto:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Aplicável",
                justificativa="Não houve parcelamento."
            )
        
        # Valor de cada parcela
        valor_parcela = [
            "cada parcela", "valor da parcela", "parcela de", "por parcela",
            "mensalmente", "por mes", "por mês"
        ]
        
        # Padrão de valores
        import re
        padrao_valores = r'\d+[,.]?\d*\s*reais?|r\$\s*\d+[,.]?\d*'
        tem_valor_numerico = bool(re.search(padrao_valores, texto_normalizado))
        tem_valor_parcela = any(vp in texto_normalizado for vp in valor_parcela)
        
        if tem_valor_parcela and tem_valor_numerico:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Atendido",
                justificativa="Informou adequadamente o valor de cada parcela."
            )
        elif tem_valor_parcela or tem_valor_numerico:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Atendido",
                justificativa="Mencionou valor parcela, mas informação incompleta."
            )
        else:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Atendido",
                justificativa="Não informou o valor de cada parcela."
            )

## INFORMOU QUE JUROS ESTÃO INCLUSOS?
class CriterioJurosInclusos(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("4.10.5", "Informou que juros já estão inclusos no cálculo")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        falas_atendente = self._get_falas_atendente(transcricao)
        
        if not falas_atendente:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Aplicável",
                justificativa="Não há falas do atendente."
            )
        
        texto_atendente = " ".join([fala for _, fala in falas_atendente])
        texto_normalizado = _normalize_text(texto_atendente)
        
        # Contexto de parcelamento
        contexto_parcelamento = ["parcelamento", "parcelar", "acordo"]
        tem_contexto = any(ctx in texto_normalizado for ctx in contexto_parcelamento)
        
        if not tem_contexto:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Aplicável",
                justificativa="Não houve parcelamento."
            )
        
        # Informação sobre juros
        juros_inclusos = [
            "juros inclusos", "juros ja inclusos", "juros já inclusos",
            "ja esta com juros", "já está com juros", "calculo com juros", "cálculo com juros",
            "valor final", "tudo incluido", "tudo incluído", "nada mais a pagar"
        ]
        
        tem_juros = any(juros in texto_normalizado for juros in juros_inclusos)
        
        if tem_juros:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Atendido",
                justificativa="Informou que os juros já estão inclusos no cálculo."
            )
        else:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Atendido",
                justificativa="Não informou que os juros já estão inclusos."
            )

## INFORMOU FORMA DE COBRANÇA?
class CriterioFormaCobranca(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("4.10.6", "Informou a forma de cobrança das parcelas")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        falas_atendente = self._get_falas_atendente(transcricao)
        
        if not falas_atendente:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Aplicável",
                justificativa="Não há falas do atendente."
            )
        
        texto_atendente = " ".join([fala for _, fala in falas_atendente])
        texto_normalizado = _normalize_text(texto_atendente)
        
        # Contexto de parcelamento
        contexto_parcelamento = ["parcelamento", "parcelar", "acordo"]
        tem_contexto = any(ctx in texto_normalizado for ctx in contexto_parcelamento)
        
        if not tem_contexto:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Aplicável",
                justificativa="Não houve parcelamento."
            )
        
        # Formas de cobrança
        formas_cobranca = [
            "proxima conta", "próxima conta", "proxima fatura", "próxima fatura",
            "junto com a conta", "junto com fatura", "separadamente", 
            "carnê", "carne", "boleto", "debito automatico", "débito automático",
            "forma de cobranca", "forma de cobrança", "como sera cobrado", "como será cobrado"
        ]
        
        tem_forma = any(forma in texto_normalizado for forma in formas_cobranca)
        
        if tem_forma:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Atendido",
                justificativa="Informou adequadamente a forma de cobrança das parcelas."
            )
        else:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Atendido",
                justificativa="Não informou a forma de cobrança das parcelas."
            )

## INFORMOU PRIMEIRA PARCELA PRÓXIMA CONTA?
class CriterioPrimeiraParcela(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("4.10.7", "Informou que a primeira parcela virá na próxima conta")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        falas_atendente = self._get_falas_atendente(transcricao)
        
        if not falas_atendente:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Aplicável",
                justificativa="Não há falas do atendente."
            )
        
        texto_atendente = " ".join([fala for _, fala in falas_atendente])
        texto_normalizado = _normalize_text(texto_atendente)
        
        # Contexto de parcelamento
        contexto_parcelamento = ["parcelamento", "parcelar", "acordo"]
        tem_contexto = any(ctx in texto_normalizado for ctx in contexto_parcelamento)
        
        if not tem_contexto:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Aplicável",
                justificativa="Não houve parcelamento."
            )
        
        # Primeira parcela na próxima conta
        primeira_parcela = [
            "primeira parcela", "primeira prestacao", "primeira prestação",
            "proxima conta", "próxima conta", "proxima fatura", "próxima fatura",
            "comeca na proxima", "começa na próxima", "inicia na proxima", "inicia na próxima"
        ]
        
        tem_primeira = any(primeira in texto_normalizado for primeira in primeira_parcela)
        
        if tem_primeira:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Atendido",
                justificativa="Informou que a primeira parcela virá na próxima conta."
            )
        else:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Atendido",
                justificativa="Não informou quando será cobrada a primeira parcela."
            )

## INFORMOU QUE NÃO PODE CANCELAR?
class CriterioNaoPodeCancelar(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("4.10.8", "Informou que não pode cancelar após confirmação")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        falas_atendente = self._get_falas_atendente(transcricao)
        
        if not falas_atendente:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Aplicável",
                justificativa="Não há falas do atendente."
            )
        
        texto_atendente = " ".join([fala for _, fala in falas_atendente])
        texto_normalizado = _normalize_text(texto_atendente)
        
        # Contexto de parcelamento
        contexto_parcelamento = ["parcelamento", "parcelar", "acordo"]
        tem_contexto = any(ctx in texto_normalizado for ctx in contexto_parcelamento)
        
        if not tem_contexto:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Aplicável",
                justificativa="Não houve parcelamento."
            )
        
        # Não pode cancelar
        nao_cancelar = [
            "nao pode cancelar", "não pode cancelar", "nao da para cancelar", "não dá para cancelar",
            "irreversivel", "irreversível", "definitivo", "nao tem volta", "não tem volta",
            "confirmando nao volta", "confirmando não volta", "sem cancelamento"
        ]
        
        tem_nao_cancelar = any(cancelar in texto_normalizado for cancelar in nao_cancelar)
        
        if tem_nao_cancelar:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Atendido",
                justificativa="Informou que não pode cancelar após confirmação."
            )
        else:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Atendido",
                justificativa="Não informou sobre a impossibilidade de cancelamento."
            )

## CONFIRMOU O PARCELAMENTO COM CLIENTE?
class CriterioConfirmacaoParcelamento(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("4.10.9", "Confirmou o parcelamento com o cliente")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        falas_atendente = self._get_falas_atendente(transcricao)
        
        if not falas_atendente:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Aplicável",
                justificativa="Não há falas do atendente."
            )
        
        texto_atendente = " ".join([fala for _, fala in falas_atendente])
        texto_normalizado = _normalize_text(texto_atendente)
        
        # Contexto de parcelamento
        contexto_parcelamento = ["parcelamento", "parcelar", "acordo"]
        tem_contexto = any(ctx in texto_normalizado for ctx in contexto_parcelamento)
        
        if not tem_contexto:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Aplicável",
                justificativa="Não houve parcelamento."
            )
        
        # Confirmação do cliente
        confirmacao = [
            "confirma", "concorda", "aceita", "esta de acordo", "está de acordo",
            "ok para voce", "ok para você", "tudo bem", "pode ser", "fechado"
        ]
        
        # Buscar respostas do cliente
        respostas_cliente = []
        for parte in transcricao.transcript:
            if not parte.atendente:
                respostas_cliente.append(_normalize_text(parte.segment))
        
        texto_cliente = " ".join(respostas_cliente)
        
        # Atendente pedindo confirmação
        pedindo_confirmacao = any(conf in texto_normalizado for conf in confirmacao)
        
        # Cliente confirmando
        confirmacao_cliente = ["sim", "ok", "tudo bem", "pode ser", "confirmo", "aceito"]
        cliente_confirmou = any(conf in texto_cliente for conf in confirmacao_cliente)
        
        if pedindo_confirmacao and cliente_confirmou:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Atendido",
                justificativa="Confirmou adequadamente o parcelamento com o cliente."
            )
        elif pedindo_confirmacao:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Atendido",
                justificativa="Pediu confirmação, mas resposta do cliente não clara."
            )
        else:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Atendido",
                justificativa="Não confirmou adequadamente o parcelamento."
            )

## VALIDAÇÃO FINAL DO PARCELAMENTO?
class CriterioValidacaoFinalParcelamento(CriterioVerifier):
    def __init__(self) -> None:
        super().__init__("4.10.10", "Realizou validação final do parcelamento")

    def verificar(self, transcricao: TranscricaoInput) -> ResultadoCriterio:
        falas_atendente = self._get_falas_atendente(transcricao)
        
        if not falas_atendente:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Aplicável",
                justificativa="Não há falas do atendente."
            )
        
        texto_atendente = " ".join([fala for _, fala in falas_atendente])
        texto_normalizado = _normalize_text(texto_atendente)
        
        # Contexto de parcelamento
        contexto_parcelamento = ["parcelamento", "parcelar", "acordo"]
        tem_contexto = any(ctx in texto_normalizado for ctx in contexto_parcelamento)
        
        if not tem_contexto:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Aplicável",
                justificativa="Não houve parcelamento."
            )
        
        # Validação final
        validacao_final = [
            "entao esta fechado", "então está fechado", "perfeito", "finalizado",
            "acordo feito", "parcelamento confirmado", "tudo certo", "esta confirmado", "está confirmado",
            "efetivado", "processado", "realizado com sucesso"
        ]
        
        tem_validacao = any(val in texto_normalizado for val in validacao_final)
        
        if tem_validacao:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Atendido",
                justificativa="Realizou validação final adequada do parcelamento."
            )
        else:
            return ResultadoCriterio(
                criterio_id=self.criterio_id,
                descricao=self.descricao,
                status="Não Atendido",
                justificativa="Não realizou validação final do parcelamento."
            )


# Registro central de critérios
todos_os_criterios: List[CriterioVerifier] = [
    # Grupo 1 - Abertura e Procedimentos
    CriterioAberturaContatoComgas(),
    CriterioSaudacaoInicial(),
    CriterioVerificouSegmento(),
    CriterioSolicitouCPF(),
    CriterioSolicitouNome(),
    CriterioInformouProtocolo(),
    CriterioRegistrouSolicitacao(),
    CriterioInformouPrazo(),
    CriterioVerificouDuvidaAdicional(),
    CriterioEncerramentoPadrao(),
    # Grupo 2 - Comunicação e Soft Skills
    CriterioCordialidade(),
    CriterioEmpatia(),
    CriterioClareza(),
    CriterioArgumentacao(),
    CriterioUsoGerundio(),
    CriterioViciosLinguagem(),
    CriterioEscutaAtiva(),
    # Grupo 3 - Critérios Específicos de Negócio
    CriterioIncentivouCanaisDigitais(),
    CriterioSondouNotaBaixa(),
    CriterioConfirmouEnderecoEmergencia(),
    CriterioConfirmouDadosFatura(),
    CriterioOfereceuSegundaVia(),
    CriterioExplicouCobranca(),
    CriterioContestacaoFatura(),
    CriterioVerificouPagamento(),
    CriterioVerificouDebitoAutomatico(),
    # Grupo 4 - Critérios de Timing
    CriterioAtendimentoCincoSegundos(),
    CriterioRetornoUmMinuto(),
    CriterioProlongouAtendimento(),
    # Grupo 5 - Critérios de Confirmação de Dados
    CriterioConfirmacaoDadosSem08000(),
    CriterioCriouPessoaContato(),
    CriterioValidouEmail(),
    CriterioValidouTelefone(),
    # Grupo 6 - Critérios com Análise Semântica Avançada (NOVOS)
    CriterioSondagemPedido(),
    CriterioAnalisouHistoricoFaturamento(),
    CriterioInformouReajusteTarifario(),
    CriterioArgumentacaoClara(),
    
    # Grupo 7: Critérios NCG - Falhas Graves (Peso 100)
    CriterioComentariosNegativosAtendimento(),
    CriterioComentariosNegativosComgas(),
    CriterioPalavrasBaixoCalao(),
    CriterioInformacoesNaoVeridicas(),
    
    # Grupo 8: Critérios NCG - Procedimentos Críticos (Peso 100)
    CriterioProcedimentoIncorretoImpactoFinanceiro(),
    CriterioDirecionamentoIncorretoSTs(),
    CriterioRegistroIncompletoSolicitacao(),
    CriterioConfirmacaoDadosInadequada(),
    CriterioDesconexaoIndevida(),
    CriterioInducaoEncerramento(),
    
    # Grupo 9: Critérios de Abertura/Encerramento (Peso 2-3)
    CriterioAberturaIdentificacaoComgas(),
    CriterioFraseologiaRetorno(),
    CriterioEncerramentoCorreto(),
    
    # Grupo 10: Critérios de Condução do Atendimento (Peso 5-6)
    CriterioEmpatia(),
    CriterioCordialidade(),
    CriterioLinguagemCorreta(),
    CriterioEscutaAtiva(),
    
    # Grupo 11: Critérios de Procedimento de Espera (Peso 5)
    CriterioSinalizacaoAusencia(),
    CriterioRetornoPosicionamento(),
    
    # Grupo 12: Critérios de Processos Básicos (Peso 5-16)
    CriterioCriouPessoaContatoProcessos(),
    CriterioAnaliseHistoricoContatos(),
    CriterioCategorizacaoSTs(),
    
    # Grupo 13: Critérios NCG Procedimentais Específicos (Peso 100)
    CriterioCadastroDebitoAutomatico(),
    CriterioInformacaoPrazos(),
    CriterioInformacaoValores(),
    
    # Grupo 14: Critérios Finais Críticos (Peso 100)
    CriterioOfertaDebitoAutomatico(),
    CriterioOfertaContaEmail(),
    CriterioFomentoComgasVirtual(),
    
    # Grupo 15: NCG Parcelamento (Peso 100)
    CriterioCadastroFaturaEmail(),
    CriterioAberturaClassificacaoOS(),
    CriterioSalvouGerouOS(),
    CriterioProcedimentoCompletoCorreto(),
    
    # Grupo 16: NCG Análise de Parcelamento (Peso 100)
    CriterioAnaliseParcelamento(),
    CriterioRegrasParcelamento(),
    CriterioVerificacaoSegmento(),
    CriterioStatusInstalacao(),
    
    # Grupo 17: NCG Parcelamento Efetivado (Peso 100) - 10 critérios
    CriterioParcelamentoEfetivado(),
    CriterioValorTotalDebito(),
    CriterioContasParceladas(),
    CriterioQuantidadeParcelas(),
    CriterioValorCadaParcela(),
    CriterioJurosInclusos(),
    CriterioFormaCobranca(),
    CriterioPrimeiraParcela(),
    CriterioNaoPodeCancelar(),
    CriterioConfirmacaoParcelamento(),
    CriterioValidacaoFinalParcelamento(),
]



