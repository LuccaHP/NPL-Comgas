from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import List, Optional, Literal, Dict, Any
import os
from datetime import datetime
from langchain_openai import ChatOpenAI
from langchain.schema import HumanMessage, SystemMessage, AIMessage

# Imports para integração RAG
from clients.rag_client import get_rag_client
from utils.report_formatter import format_general_report, format_individual_report
from api.pdf_downloads import router as pdf_router


class ChatMessage(BaseModel):
    id: str
    text: str
    sender: Literal['user', 'bot']
    timestamp: Optional[str] = None


class ChatRequest(BaseModel):
    messages: List[ChatMessage] = Field(default_factory=list)
    query: str


class ChatResponse(BaseModel):
    reply: str
    tool_trigger: Optional[str] = None


class PDFToolRequest(BaseModel):
    query: str
    context: Optional[str] = None


class PDFToolResponse(BaseModel):
    status: str
    message: str
    report_type: Optional[str] = None
    download_endpoint: Optional[str] = None
    metadata: Optional[Dict[str, Any]] = None


PROJECT_CONTEXT = (
    "Nome: S.O. System (Comgás) — solução para análise automatizada de qualidade de chamadas.\n"
    "Problema atual: ~1% das chamadas é avaliado manualmente; alta carga operacional, baixa padronização, lentidão para gerar insights.\n"
    "Objetivo: automatizar e escalar a avaliação para ≥20% sem aumento proporcional de custos, com critérios objetivos e relatórios rápidos.\n"
    "Componentes: Frontend (Next.js/TS), Backend FastAPI (nlp_service), LLM Service (este serviço), STT IBM Watson (diarização), RAG/PostgreSQL, Dashboard.\n"
    "Funcionalidades (RFs principais): Upload de áudios/transcrições; Classificação de qualidade (score + metadados); Chatbot para consultas (texto/voz); Geração de relatórios (PDF/CSV); Dashboard com estatísticas em tempo real.\n"
    "PLN/Qualidade: 84 critérios de QA cobrem abertura/encerramento, empatia/cordialidade, prazos/protocolo, vícios/gerúndio, etc.; análise híbrida (regras + modelos).\n"
    "Dashboard: Métricas incluem total de ligações, score médio, duração média, distribuição de qualidade, palavras mais mencionadas, tendências temporais.\n"
    "TO-BE: pipeline automatizado — transcrição (STT), normalização, segmentação, extração (entidades/intenções/tópicos), avaliação de qualidade, KPIs e dashboard.\n"
    "RNFs: Docker/Compose; arquitetura modular; anonimização/LGPD; desempenho (chat ≤7–12s); tolerância a falhas.\n"
    "Consultas: Posso responder sobre estatísticas gerais, métricas do sistema, relatórios de ligações específicas ou gerar PDFs sob demanda.\n"
)


def enhanced_intent_detection(user_text: str) -> Optional[str]:
    """
    Detecção aprimorada de intenção para relatórios e consultas
    
    Args:
        user_text: Texto do usuário
        
    Returns:
        'pdf_individual', 'pdf_general', 'dashboard_stats' ou None
    """
    text = user_text.lower()
    
    # 1. Verificar se é uma consulta sobre estatísticas/dashboard
    dashboard_keywords = [
        "quantas ligações", "quantas chamadas", "total de ligações", "total de chamadas",
        "estatísticas", "estatisticas", "métricas", "metricas", "kpis",
        "dashboard", "painel", "números", "score médio", "score medio",
        "média de", "media de", "duração média", "duracao media",
        "palavras mais", "tendência", "tendencia", "ao longo do tempo",
        "performance", "desempenho", "resumo geral", "overview",
        "quantidade de", "número de", "numero de"
    ]
    
    # Se menciona estatísticas sem pedir relatório PDF específico
    has_dashboard_keyword = any(keyword in text for keyword in dashboard_keywords)
    if has_dashboard_keyword and "relatório" not in text and "relatorio" not in text and "pdf" not in text:
        return "dashboard_stats"
    
    # 2. Verificar se contém UUID/call_id -> sempre individual
    call_id = extract_call_id_from_text(text)
    if call_id:
        return "pdf_individual"
    
    # 3. Palavras-chave para relatório INDIVIDUAL
    individual_keywords = [
        "desta ligação", "desta chamada", "da ligação", "da chamada",
        "esta ligação", "esta chamada", "essa ligação", "essa chamada",
        "ligação específica", "chamada específica", "análise individual",
        "relatório individual", "relatório específico", "detalhes da",
        "informações da", "dados da ligação", "dados da chamada"
    ]
    
    # 4. Palavras-chave para relatório GERAL
    general_keywords = [
        "relatório geral", "diagnóstico geral", "estatísticas gerais",
        "resumo geral", "consolidado", "todas as ligações", "todas as chamadas",
        "estatísticas do sistema", "performance geral"
    ]
    
    # 5. Keywords gerais de relatório
    report_keywords = [
        "relatório", "relatorio", "report", "análise", "analise",
        "diagnóstico", "diagnostico", "exportar", "gerar"
    ]
    
    # 6. Verificar padrões específicos primeiro
    for keyword in individual_keywords:
        if keyword in text:
            return "pdf_individual"
    
    for keyword in general_keywords:
        if keyword in text:
            return "pdf_general"
    
    # 7. Se tem keywords de relatório mas não é específico, assume geral
    if any(keyword in text for keyword in report_keywords):
        # Verifica se menciona números/IDs que podem ser call_id
        import re
        if re.search(r'\b[a-f0-9-]{8,}\b', text):  # Possível ID fragmentado
            return "pdf_individual"
        return "pdf_general"
    
    return None


def simple_heuristic_tool_trigger(user_text: str) -> Optional[str]:
    """Mantido para compatibilidade, mas usa detecção aprimorada"""
    return enhanced_intent_detection(user_text)


def extract_call_id_from_text(text: str) -> Optional[str]:
    """
    Extrai call_id (UUID) do texto do usuário
    
    Args:
        text: Texto do usuário
        
    Returns:
        Call ID encontrado ou None
    """
    import re
    
    # Padrões para UUID
    uuid_patterns = [
        r'\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b',  # UUID completo
        r'\b[0-9a-f]{32}\b',  # UUID sem hífens
        r'\b[A-Za-z0-9]{8}-[A-Za-z0-9]{4}-[A-Za-z0-9]{4}-[A-Za-z0-9]{4}-[A-Za-z0-9]{12}\b'  # UUID case insensitive
    ]
    
    text_lower = text.lower()
    
    for pattern in uuid_patterns:
        matches = re.findall(pattern, text_lower, re.IGNORECASE)
        if matches:
            return matches[0]  # Retorna o primeiro UUID encontrado
    
    # Padrões mais flexíveis para IDs mencionados pelo usuário
    flexible_patterns = [
        r'id[:\s]+([a-f0-9-]{8,})',  # "id: abc-123-def"
        r'ligação[:\s]+([a-f0-9-]{8,})',  # "ligação: abc-123"  
        r'chamada[:\s]+([a-f0-9-]{8,})',  # "chamada: def-456"
        r'análise[:\s]+([a-f0-9-]{8,})',  # "análise: 789-ghi"
    ]
    
    for pattern in flexible_patterns:
        matches = re.findall(pattern, text_lower)
        if matches:
            return matches[0]
    
    return None


app = FastAPI(title="LLM Service", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Incluir routers de PDF downloads
app.include_router(pdf_router)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/api/chat", response_model=ChatResponse)
def chat(req: ChatRequest):
    user = req.query.strip()
    if not user:
        raise HTTPException(status_code=400, detail="query is required")

    tool = simple_heuristic_tool_trigger(user)

    api_key = os.getenv("OPENAI_API_KEY")
    model_name = os.getenv("OPENAI_MODEL", "gpt-4o-mini")

    messages = [
        SystemMessage(content=(
            "Você é o assistente do projeto S.O. System da Comgás. Responda em português (pt-BR), "
            "com clareza e objetividade. Quando o usuário perguntar sobre estatísticas, métricas, "
            "números do sistema ou dashboard, forneça informações relevantes e sugira consultar o dashboard "
            "ou solicitar um relatório em PDF para detalhes. Seja prestativo e direto.\n\n"
            f"Contexto do projeto (resumo):\n{PROJECT_CONTEXT}"
        )),
        HumanMessage(content=user)
    ]

    if api_key:
        try:
            llm = ChatOpenAI(model=model_name, temperature=0.2, api_key=api_key)

            history: List = []
            for m in req.messages[-8:]:  # last 8 turns for brevity
                if m.sender == 'user':
                    history.append(HumanMessage(content=m.text))
                else:
                    history.append(AIMessage(content=m.text))

            conversation = [messages[0], *history, messages[1]]
            response = llm.invoke(conversation)

            reply_text = response.content if hasattr(response, 'content') else str(response)
            return ChatResponse(reply=reply_text, tool_trigger=tool)
        except Exception:
            pass

    # Fallback: resposta contextual sem chamar OpenAI
    fallback = (
        "Sou o assistente do S.O. System. Posso ajudar com dúvidas sobre upload, análise de qualidade (84 critérios), "
        "STT IBM Watson, chatbot e relatórios. Diga o que você precisa."
    )
    return ChatResponse(reply=fallback, tool_trigger=tool)


@app.post("/api/tools/pdf/individual", response_model=PDFToolResponse)
async def tool_pdf_individual(request: PDFToolRequest):
    """Tool para relatório individual - gera PDF real com metadados estruturados"""
    pdf_path: Optional[str] = None
    try:
        from utils.pdf_generator import get_pdf_generator

        # Extrair call_id do contexto ou query
        call_id = extract_call_id_from_text(f"{request.query} {request.context or ''}")

        if not call_id:
            return PDFToolResponse(
                status="error",
                message="❌ Call ID não encontrado. Informe o identificador da ligação (ex: 'relatório da ligação 123e4567-e89b-12d3-a456-426614174000')."
            )

        # Buscar análise específica via RAG
        rag_client = get_rag_client()
        analysis = await rag_client.get_call_analysis(call_id)

        if not analysis:
            return PDFToolResponse(status="error", message=f"❌ Análise {call_id} não encontrada no sistema.")

        # Gerar PDF físico
        pdf_generator = get_pdf_generator()
        pdf_path = pdf_generator.generate_individual_report_pdf(analysis)

        # Montar relatório textual (armazenado somente em metadata)
        text_report = format_individual_report(analysis)

        qa_details = analysis.get('criteria_details', {}) or {}
        metadata = {
            "call_id": call_id,
            "filename": analysis.get('filename'),
            "score": (analysis.get('nlp_scores') or {}).get('overall_score'),
            "created_at": analysis.get('created_at'),
            "qa_summary": {
                "atendidos": qa_details.get('atendidos'),
                "nao_atendidos": qa_details.get('nao_atendidos'),
                "nao_aplicaveis": qa_details.get('nao_aplicaveis'),
                "total": (qa_details.get('atendidos', 0) or 0)
                         + (qa_details.get('nao_atendidos', 0) or 0)
                         + (qa_details.get('nao_aplicaveis', 0) or 0)
            },
            "text_summary": text_report,
            "generated_at": datetime.utcnow().isoformat()
        }

        return PDFToolResponse(
            status="ok",
            message="",
            report_type="pdf_individual",
            download_endpoint=f"/api/tools/pdf/individual/download/{call_id}",
            metadata=metadata
        )

    except Exception as e:
        return PDFToolResponse(
            status="error",
            message=f"❌ Erro ao gerar relatório individual: {str(e)}"
        )
    finally:
        if pdf_path and os.path.exists(pdf_path):
            try:
                os.unlink(pdf_path)
            except OSError:
                pass


@app.post("/api/tools/pdf/general", response_model=PDFToolResponse)
async def tool_pdf_general(_: PDFToolRequest):
    """Tool para relatório geral - gera PDF real com dados estruturados"""
    pdf_path: Optional[str] = None
    try:
        from utils.pdf_generator import get_pdf_generator

        # Buscar estatísticas via RAG
        rag_client = get_rag_client()
        raw_stats = await rag_client.get_statistics()

        if not raw_stats:
            return PDFToolResponse(status="error", message="❌ Nenhuma estatística disponível para gerar o relatório.")

        total_calls = raw_stats.get('total_calls') or raw_stats.get('totalCalls') or 0
        avg_score = raw_stats.get('avg_score') or raw_stats.get('average_score') or raw_stats.get('avgScore') or 0
        score_distribution = raw_stats.get('score_distribution') or raw_stats.get('distribution') or {}

        normalized_stats = {
            "total_calls": total_calls,
            "avg_score": avg_score,
            "score_distribution": {
                "excellent": score_distribution.get('excellent') or score_distribution.get('80-100') or score_distribution.get('high') or 0,
                "good": score_distribution.get('good') or score_distribution.get('60-79') or score_distribution.get('medium') or 0,
                "fair": score_distribution.get('fair') or score_distribution.get('regular') or score_distribution.get('50-69') or 0,
                "poor": score_distribution.get('poor') or score_distribution.get('0-59') or score_distribution.get('low') or 0
            }
        }

        # Gerar PDF
        pdf_generator = get_pdf_generator()
        pdf_path = pdf_generator.generate_general_report_pdf(normalized_stats)

        # Formatar resposta textual (armazenado apenas como metadado)
        text_report = format_general_report(normalized_stats)

        metadata = {
            "stats": normalized_stats,
            "text_summary": text_report,
            "generated_at": datetime.utcnow().isoformat()
        }

        return PDFToolResponse(
            status="ok",
            message="",
            report_type="pdf_general",
            download_endpoint="/api/tools/pdf/general/download",
            metadata=metadata
        )

    except Exception as e:
        return PDFToolResponse(
            status="error",
            message=f"❌ Erro ao gerar relatório geral: {str(e)}"
        )
    finally:
        if pdf_path and os.path.exists(pdf_path):
            try:
                os.unlink(pdf_path)
            except OSError:
                pass


class DashboardStatsResponse(BaseModel):
    status: str
    message: str
    stats: Optional[Dict[str, Any]] = None


@app.post("/api/tools/dashboard/stats", response_model=DashboardStatsResponse)
async def tool_dashboard_stats(_: PDFToolRequest):
    """Tool para consulta de estatísticas do dashboard - retorna dados em texto"""
    try:
        # Buscar estatísticas via RAG
        rag_client = get_rag_client()
        raw_stats = await rag_client.get_statistics()

        if not raw_stats:
            return DashboardStatsResponse(
                status="error",
                message="❌ Nenhuma estatística disponível no sistema."
            )

        total_calls = raw_stats.get('total_calls', 0)
        avg_score = raw_stats.get('average_score', 0)
        avg_duration = raw_stats.get('average_duration_seconds', 0)
        score_dist = raw_stats.get('score_distribution', {})
        top_words = raw_stats.get('most_repeated_words', [])[:5]
        
        # Formatar resposta textual amigável
        # Backend now returns average_score already as 0-100 percentage
        avg_score_percent = float(avg_score)
        duration_min = avg_duration // 60
        duration_sec = avg_duration % 60
        
        message_parts = [
            f"📊 **Estatísticas do Sistema S.O. (Comgás)**\n",
            f"📞 **Total de ligações analisadas:** {total_calls}",
            f"⭐ **Score médio de qualidade:** {avg_score_percent:.1f}%",
            f"⏱️ **Duração média:** {duration_min}min {duration_sec}s",
        ]
        
        if score_dist:
            message_parts.append("\n📈 **Distribuição de qualidade:**")
            message_parts.append(f"  • Excelente (90-100%): {score_dist.get('excellent', 0)} ligações")
            message_parts.append(f"  • Bom (70-89%): {score_dist.get('good', 0)} ligações")
            message_parts.append(f"  • Regular (50-69%): {score_dist.get('fair', 0)} ligações")
            message_parts.append(f"  • Ruim (<50%): {score_dist.get('poor', 0)} ligações")
        
        if top_words:
            message_parts.append("\n🔤 **Palavras mais mencionadas:**")
            for i, word_data in enumerate(top_words, 1):
                word = word_data.get('word', 'N/A')
                count = word_data.get('count', 0)
                message_parts.append(f"  {i}. '{word}' ({count}x)")
        
        message_parts.append("\n💡 Para mais detalhes, visite o dashboard ou solicite um relatório geral em PDF.")
        
        formatted_message = "\n".join(message_parts)

        return DashboardStatsResponse(
            status="ok",
            message=formatted_message,
            stats=raw_stats
        )

    except Exception as e:
        return DashboardStatsResponse(
            status="error",
            message=f"❌ Erro ao consultar estatísticas: {str(e)}"
        )


