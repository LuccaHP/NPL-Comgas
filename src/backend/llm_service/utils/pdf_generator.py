"""
Gerador de PDFs para relatórios RAG
Converte relatórios em arquivos PDF bem formatados
"""

from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
from datetime import datetime
import os
import tempfile
from typing import Dict, Any, List
import re


class RAGPDFGenerator:
    """Gerador de PDFs para relatórios RAG"""
    
    def __init__(self):
        self.styles = getSampleStyleSheet()
        self._create_custom_styles()
    
    def _create_custom_styles(self):
        """Cria estilos customizados para o PDF"""
        
        # Título principal
        self.styles.add(ParagraphStyle(
            name='MainTitle',
            parent=self.styles['Title'],
            fontSize=20,
            textColor=colors.darkblue,
            alignment=TA_CENTER,
            spaceAfter=20
        ))
        
        # Subtítulo
        self.styles.add(ParagraphStyle(
            name='SubTitle',
            parent=self.styles['Heading2'],
            fontSize=14,
            textColor=colors.darkblue,
            spaceBefore=15,
            spaceAfter=10
        ))
        
        # Texto destacado
        self.styles.add(ParagraphStyle(
            name='Highlight',
            parent=self.styles['Normal'],
            fontSize=11,
            textColor=colors.darkgreen,
            leftIndent=20
        ))
        
        # Métricas
        self.styles.add(ParagraphStyle(
            name='Metric',
            parent=self.styles['Normal'],
            fontSize=12,
            textColor=colors.black,
            leftIndent=15,
            bulletIndent=10
        ))

        self.styles.add(ParagraphStyle(
            name='PerformanceBanner',
            parent=self.styles['Normal'],
            fontSize=12,
            textColor=colors.darkgreen,
            leftIndent=20,
            fontName='Helvetica-Bold'
        ))

    def _build_table(self, data: List[List[Any]], *, col_widths: List[float] | None = None) -> Table:
        """Cria uma tabela com o padrão visual dos relatórios"""

        table = Table(data, colWidths=col_widths)
        table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.darkblue),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 11),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.lightgrey),
            ('GRID', (0, 0), (-1, -1), 1, colors.black)
        ]))
        return table
    
    def generate_general_report_pdf(self, stats: Dict[str, Any]) -> str:
        """
        Gera PDF do relatório geral
        
        Returns:
            Caminho do arquivo PDF gerado
        """
        # Criar arquivo temporário
        temp_file = tempfile.NamedTemporaryFile(delete=False, suffix='.pdf')
        temp_path = temp_file.name
        temp_file.close()
        
        # Criar documento PDF
        doc = SimpleDocTemplate(temp_path, pagesize=A4, 
                               rightMargin=72, leftMargin=72,
                               topMargin=72, bottomMargin=18)
        
        story = []
        
        # Header
        story.append(Paragraph("📊 RELATÓRIO GERAL DO SISTEMA", self.styles['MainTitle']))
        story.append(Paragraph("S.O. System - Análise de Qualidade de Chamadas", self.styles['Heading3']))
        story.append(Spacer(1, 20))
        
        # Métricas principais
        story.append(Paragraph("🔢 MÉTRICAS PRINCIPAIS", self.styles['SubTitle']))
        
        total_calls = stats.get('total_calls', 0)
        # Backend now always returns scores in 0-100 format
        avg_score = stats.get('avg_score') or stats.get('average_score') or 0.0
        
        metrics_data = [
            ['Métrica', 'Valor'],
            ['Total de Ligações Analisadas', f'{total_calls:,}'],
            ['Score Médio de Qualidade', f'{avg_score:.1f}/100'],
            ['Data do Relatório', datetime.now().strftime('%d/%m/%Y às %H:%M')]
        ]
        
        metrics_table = self._build_table(metrics_data)
        story.append(metrics_table)
        story.append(Spacer(1, 20))
        
        # Distribuição de qualidade
        story.append(Paragraph("📈 DISTRIBUIÇÃO DE QUALIDADE", self.styles['SubTitle']))

        distribution = stats.get('score_distribution', {}) or {}
        excellent = int(distribution.get('excellent') or distribution.get('high') or 0)
        good = int(distribution.get('good') or distribution.get('medium') or 0)
        fair = int(distribution.get('fair') or distribution.get('regular') or 0)
        poor = int(distribution.get('poor') or distribution.get('low') or 0)

        if total_calls > 0:
            dist_data = [
                ['Categoria', 'Quantidade', 'Percentual'],
                ['🟢 Excelente (90-100%)', str(excellent), f'{(excellent / total_calls * 100):.1f}%'],
                ['🔵 Boa (70-89%)', str(good), f'{(good / total_calls * 100):.1f}%'],
                ['🟡 Regular (50-69%)', str(fair), f'{(fair / total_calls * 100):.1f}%'],
                ['🔴 Inadequada (0-49%)', str(poor), f'{(poor / total_calls * 100):.1f}%']
            ]
        else:
            dist_data = [
                ['Categoria', 'Quantidade', 'Percentual'],
                ['Nenhum dado disponível', '0', '0%']
            ]

        dist_table = self._build_table(dist_data)
        story.append(dist_table)
        story.append(Spacer(1, 20))

        # Avaliação geral
        story.append(Paragraph("🎯 AVALIAÇÃO GERAL", self.styles['SubTitle']))
        if avg_score >= 90:
            summary_text = "✅ Desempenho geral excelente com índice de qualidade muito alto"
            summary_color = colors.darkgreen
        elif avg_score >= 70:
            summary_text = "⚠️ Qualidade satisfatória, mas existem oportunidades claras de melhoria"
            summary_color = colors.orange
        else:
            summary_text = "🚨 Atenção! A qualidade média está abaixo do esperado e exige ação imediata"
            summary_color = colors.red

        story.append(Paragraph(
            summary_text,
            ParagraphStyle(
                'GeneralPerformance',
                parent=self.styles['PerformanceBanner'],
                textColor=summary_color
            )
        ))
        story.append(Spacer(1, 15))

        # Insights
        story.append(Paragraph("🎯 INSIGHTS E RECOMENDAÇÕES", self.styles['SubTitle']))

        insights = []
        if avg_score >= 90:
            insights.append("✅ Excelente desempenho geral da equipe de atendimento")
        elif avg_score >= 70:
            insights.append("⚠️ Desempenho satisfatório, mas há oportunidades de melhoria")
        else:
            insights.append("🚨 Desempenho abaixo do esperado, requer ação imediata")

        if total_calls > 50:
            insights.append("📊 Base estatística robusta permite análises confiáveis")
        else:
            insights.append("⚠️ Base estatística limitada, considere coletar mais dados")

        if excellent > good + fair + poor:
            insights.append("🏆 Maioria das chamadas com excelente qualidade")
        elif poor > 0:
            insights.append("📚 Recomenda-se treinamento adicional para reduzir chamadas inadequadas")

        for insight in insights:
            story.append(Paragraph(f"• {insight}", self.styles['Metric']))

        story.append(Spacer(1, 30))
        
        # Footer
        story.append(Paragraph("_______________________________________________", self.styles['Normal']))
        story.append(Paragraph("Relatório gerado automaticamente pelo S.O. System", 
                              ParagraphStyle('Footer', parent=self.styles['Normal'], 
                                           fontSize=8, textColor=colors.grey, 
                                           alignment=TA_CENTER)))
        
        # Gerar PDF
        doc.build(story)
        
        return temp_path
    
    def generate_individual_report_pdf(self, analysis: Dict[str, Any]) -> str:
        """
        Gera PDF do relatório individual
        
        Returns:
            Caminho do arquivo PDF gerado
        """
        # Criar arquivo temporário
        temp_file = tempfile.NamedTemporaryFile(delete=False, suffix='.pdf')
        temp_path = temp_file.name
        temp_file.close()
        
        # Criar documento PDF
        doc = SimpleDocTemplate(temp_path, pagesize=A4,
                               rightMargin=72, leftMargin=72,
                               topMargin=72, bottomMargin=18)
        
        story = []
        
        # Header
        story.append(Paragraph("📋 RELATÓRIO INDIVIDUAL DA LIGAÇÃO", self.styles['MainTitle']))
        story.append(Paragraph("S.O. System - Análise Detalhada", self.styles['Heading3']))
        story.append(Spacer(1, 20))
        
        # Identificação
        call_id = analysis.get('id', 'N/A')
        filename = analysis.get('filename', 'N/A')
        # Backend now returns scores in 0-100 format
        score = analysis.get('overall_score', 0.0)
        created_at = analysis.get('created_at', '')
        
        story.append(Paragraph("📞 IDENTIFICAÇÃO DA LIGAÇÃO", self.styles['SubTitle']))
        
        id_data = [
            ['Campo', 'Valor'],
            ['ID da Ligação', call_id],
            ['Nome do Arquivo', filename],
            ['Score de Qualidade', f'{score:.1f}/100'],
            ['Data da Análise', created_at[:19] if created_at else 'N/A'],
            ['Duração', f"{analysis.get('duration_seconds', 0)//60}min {analysis.get('duration_seconds', 0)%60}s"]
        ]
        
        id_table = self._build_table(id_data, col_widths=[2*inch, 4*inch])
        id_table.setStyle(TableStyle([
            ('ALIGN', (0, 0), (0, -1), 'LEFT'),
            ('ALIGN', (1, 0), (1, -1), 'LEFT'),
        ]))
        story.append(id_table)
        story.append(Spacer(1, 20))
        
        # Performance
        story.append(Paragraph("🎯 AVALIAÇÃO DE PERFORMANCE", self.styles['SubTitle']))
        
        if score >= 90:
            performance = "✅ EXCELENTE - Ligação de alta qualidade"
            color = colors.darkgreen
        elif score >= 70:
            performance = "⚠️ SATISFATÓRIA - Alguns pontos para melhorar"
            color = colors.orange
        else:
            performance = "🚨 INADEQUADA - Requer atenção e treinamento"
            color = colors.red
            
        story.append(Paragraph(performance, 
                              ParagraphStyle('Performance', parent=self.styles['Normal'],
                                           fontSize=12, textColor=color, 
                                           leftIndent=20, fontName='Helvetica-Bold')))
        story.append(Spacer(1, 15))
        
        # Transcrição (preview)
        transcript = analysis.get('transcript_full', '')
        if transcript:
            story.append(Paragraph("📝 PRÉVIA DA TRANSCRIÇÃO", self.styles['SubTitle']))
            
            # Limitar transcrição para PDF
            preview = transcript[:500] + "..." if len(transcript) > 500 else transcript
            story.append(Paragraph(preview, 
                                 ParagraphStyle('Transcript', parent=self.styles['Normal'],
                                              fontSize=9, leftIndent=20, rightIndent=20,
                                              fontName='Helvetica-Oblique')))
            story.append(Spacer(1, 15))
        
        # Métricas técnicas
        story.append(Paragraph("🔧 MÉTRICAS TÉCNICAS", self.styles['SubTitle']))
        
        tech_data = [
            ['Métrica', 'Valor'],
            ['Confiança Watson', f"{analysis.get('watson_confidence', 0)*100:.1f}%" if analysis.get('watson_confidence') else 'N/A'],
            ['Número de Locutores', str(analysis.get('speaker_count', 'N/A'))],
            ['Critérios Aprovados', str(analysis.get('passed_criteria_count', 'N/A'))],
            ['Critérios Reprovados', str(analysis.get('failed_criteria_count', 'N/A'))]
        ]
        
        tech_table = self._build_table(tech_data)
        story.append(tech_table)
        story.append(Spacer(1, 30))
        
        # Footer
        story.append(Paragraph("_______________________________________________", self.styles['Normal']))
        story.append(Paragraph("Relatório gerado automaticamente pelo S.O. System", 
                              ParagraphStyle('Footer', parent=self.styles['Normal'], 
                                           fontSize=8, textColor=colors.grey, 
                                           alignment=TA_CENTER)))
        
        # Gerar PDF
        doc.build(story)
        
        return temp_path


# Instância singleton
_pdf_generator = None

def get_pdf_generator() -> RAGPDFGenerator:
    """Retorna instância singleton do gerador PDF"""
    global _pdf_generator
    if _pdf_generator is None:
        _pdf_generator = RAGPDFGenerator()
    return _pdf_generator