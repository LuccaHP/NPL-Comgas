"""
Formatadores para relatórios gerados pelos tools do LLM
Convertem dados RAG em relatórios legíveis em português
"""

from typing import Dict, Any, List
from datetime import datetime
import json


def format_general_report(stats: Dict[str, Any]) -> str:
    """
    Formata estatísticas agregadas em relatório geral
    
    Args:
        stats: Dados de /v1/calls/stats
        
    Returns:
        Relatório consolidado formatado
    """
    try:
        # Extrair métricas principais
        total_calls = stats.get('total_calls') or stats.get('totalCalls') or 0
        avg_score = stats.get('avg_score') or stats.get('average_score') or stats.get('avgScore') or 0.0
        avg_duration = stats.get('avg_duration_sec') or stats.get('average_duration') or stats.get('avgDurationSec') or 0
        
        # Backend always returns scores in 0-100 format now
        avg_score_display = avg_score
        
        # Distribuição de qualidade
        score_distribution = stats.get('score_distribution') or stats.get('distribution') or {}
        high_quality = score_distribution.get('80-100') or score_distribution.get('high') or score_distribution.get('excellent') or 0
        medium_quality = score_distribution.get('60-79') or score_distribution.get('medium') or score_distribution.get('good') or 0
        low_quality = score_distribution.get('0-59') or score_distribution.get('low') or score_distribution.get('poor') or 0
        
        # Tendências temporais
        daily_stats = stats.get('daily_stats', {})
        
        # Montar relatório
        report = f"""📊 **RELATÓRIO GERAL DO SISTEMA**
        
**🔢 Métricas Principais:**
• **Total de Ligações Analisadas:** {total_calls:,}
• **Score Médio de Qualidade:** {avg_score_display:.1f}/100
• **Duração Média:** {avg_duration//60}min {avg_duration%60}s

**📈 Distribuição de Qualidade:**
• **Alta Qualidade (80-100):** {high_quality} ligações ({(high_quality/total_calls*100) if total_calls > 0 else 0:.1f}%)
• **Média Qualidade (60-79):** {medium_quality} ligações ({(medium_quality/total_calls*100) if total_calls > 0 else 0:.1f}%)
• **Baixa Qualidade (0-59):** {low_quality} ligações ({(low_quality/total_calls*100) if total_calls > 0 else 0:.1f}%)

**🎯 Insights:**"""

        # Adicionar insights baseados nos dados
        if avg_score >= 80:
            report += "\n• ✅ Excelente desempenho geral da equipe"
        elif avg_score >= 60:
            report += "\n• ⚠️ Desempenho médio, há espaço para melhorias"
        else:
            report += "\n• 🚨 Desempenho abaixo do esperado, requer atenção imediata"
            
        if total_calls > 100:
            report += f"\n• 📊 Base estatística robusta com {total_calls:,} análises"
        else:
            report += f"\n• ⚠️ Base estatística limitada ({total_calls} análises)"
            
        # Adicionar informações temporais se disponíveis
        if daily_stats:
            recent_trend = daily_stats.get('trend', 'stable')
            if recent_trend == 'improving':
                report += "\n• 📈 Tendência de melhoria nos últimos dias"
            elif recent_trend == 'declining':
                report += "\n• 📉 Tendência de declínio nos últimos dias"
            else:
                report += "\n• ➡️ Desempenho estável nos últimos dias"
        
        report += f"\n\n📅 **Relatório gerado em:** {datetime.now().strftime('%d/%m/%Y às %H:%M')}"
        
        return report
        
    except Exception as e:
        return f"❌ **Erro ao gerar relatório geral:** {str(e)}\n\nDados recebidos: {json.dumps(stats, indent=2, default=str)}"


def format_individual_report(analysis: Dict[str, Any]) -> str:
    """
    Formata análise específica em relatório individual
    
    Args:
        analysis: Dados de /v1/calls/{call_id}
        
    Returns:
        Relatório detalhado da ligação
    """
    try:
        # Extrair dados principais
        call_id = analysis.get('id', 'N/A')
        filename = analysis.get('filename', 'N/A')
        # Score is already 0-100 from backend
        score = analysis.get('overall_score', 0.0) or analysis.get('nlp_scores', {}).get('overall_score', 0.0)
        created_at = analysis.get('created_at', '')
        
        # Dados de transcrição
        transcript_data = analysis.get('transcript_data', {})
        segments = transcript_data.get('transcript', [])
        full_text = transcript_data.get('full_text', '')
        
        # Critérios QA
        qa_details = analysis.get('criteria_details', {})
        qa_results = qa_details.get('resultados', [])
        
        # Estatísticas QA
        atendidos = qa_details.get('atendidos', 0)
        nao_atendidos = qa_details.get('nao_atendidos', 0)
        nao_aplicaveis = qa_details.get('nao_aplicaveis', 0)
        total_criterios = atendidos + nao_atendidos + nao_aplicaveis
        
        # Montar relatório
        report = f"""📋 **RELATÓRIO INDIVIDUAL DA LIGAÇÃO**

**📞 Identificação:**
• **ID:** {call_id}
• **Arquivo:** {filename}
• **Data/Hora:** {created_at}
• **Score Geral:** {score:.1f}/100

**📊 Resumo da Análise QA:**
• **Total de Critérios:** {total_criterios}
• **✅ Atendidos:** {atendidos} ({(atendidos/total_criterios*100) if total_criterios > 0 else 0:.1f}%)
• **❌ Não Atendidos:** {nao_atendidos} ({(nao_atendidos/total_criterios*100) if total_criterios > 0 else 0:.1f}%)
• **➖ Não Aplicáveis:** {nao_aplicaveis} ({(nao_aplicaveis/total_criterios*100) if total_criterios > 0 else 0:.1f}%)

**🎯 Performance:**"""

        # Avaliar performance
        if score >= 80:
            report += "\n• ✅ **Excelente:** Ligação de alta qualidade"
        elif score >= 60:
            report += "\n• ⚠️ **Satisfatória:** Alguns pontos para melhorar"
        else:
            report += "\n• 🚨 **Inadequada:** Requer atenção e treinamento"

        # Adicionar principais problemas encontrados
        problemas = [r for r in qa_results if r.get('status') == 'Não Atendido']
        if problemas:
            report += f"\n\n**❌ Principais Problemas Identificados:**"
            for i, problema in enumerate(problemas[:5], 1):  # Top 5 problemas
                descricao = problema.get('descricao', 'N/A')
                justificativa = problema.get('justificativa', '')
                report += f"\n{i}. **{descricao}**"
                if justificativa:
                    report += f" - {justificativa}"

        # Adicionar pontos positivos
        sucessos = [r for r in qa_results if r.get('status') == 'Atendido']
        if sucessos:
            report += f"\n\n**✅ Pontos Positivos:**"
            for i, sucesso in enumerate(sucessos[:3], 1):  # Top 3 sucessos
                descricao = sucesso.get('descricao', 'N/A')
                report += f"\n{i}. {descricao}"

        # Estatísticas da conversa
        if segments:
            total_segments = len(segments)
            atendente_segments = len([s for s in segments if s.get('atendente', False)])
            cliente_segments = total_segments - atendente_segments
            
            report += f"\n\n**💬 Estatísticas da Conversa:**"
            report += f"\n• **Total de Segmentos:** {total_segments}"
            report += f"\n• **Falas do Atendente:** {atendente_segments} ({(atendente_segments/total_segments*100) if total_segments > 0 else 0:.1f}%)"
            report += f"\n• **Falas do Cliente:** {cliente_segments} ({(cliente_segments/total_segments*100) if total_segments > 0 else 0:.1f}%)"

        # Transcrição resumida
        if full_text and len(full_text) > 100:
            preview = full_text[:200] + "..." if len(full_text) > 200 else full_text
            report += f"\n\n**📝 Prévia da Transcrição:**\n```\n{preview}\n```"

        report += f"\n\n📅 **Relatório gerado em:** {datetime.now().strftime('%d/%m/%Y às %H:%M')}"
        
        return report
        
    except Exception as e:
        return f"❌ **Erro ao gerar relatório individual:** {str(e)}\n\nDados recebidos: {json.dumps(analysis, indent=2, default=str)}"


def format_search_results(results: List[Dict[str, Any]], query: str) -> str:
    """
    Formata resultados de busca textual
    
    Args:
        results: Lista de análises encontradas
        query: Termo de busca original
        
    Returns:
        Relatório de resultados de busca
    """
    try:
        if not results:
            return f"🔍 **Busca por '{query}'**\n\n❌ Nenhuma ligação encontrada com este termo."
        
        report = f"🔍 **Resultados da Busca: '{query}'**\n\n📊 **{len(results)} ligação(ões) encontrada(s):**\n"
        
        for i, result in enumerate(results[:10], 1):  # Top 10 resultados
            call_id = result.get('id', 'N/A')
            filename = result.get('filename', 'N/A')
            # Score is already 0-100 from backend
            score = result.get('overall_score', 0.0) or result.get('nlp_scores', {}).get('overall_score', 0.0)
            created_at = result.get('created_at', '')
            
            report += f"\n**{i}. {filename}**"
            report += f"\n   • ID: {call_id}"
            report += f"\n   • Score: {score:.1f}/100"
            report += f"\n   • Data: {created_at}"
        
        report += f"\n\n💡 **Dica:** Use 'relatório da ligação [ID]' para ver análise detalhada de qualquer resultado."
        
        return report
        
    except Exception as e:
        return f"❌ **Erro ao formatar resultados de busca:** {str(e)}"