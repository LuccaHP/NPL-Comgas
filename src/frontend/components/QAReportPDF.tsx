'use client';

import { QAAnalysisResult } from '@/types/chat';
import { FileText } from 'lucide-react';
import jsPDF from 'jspdf';

interface QAReportPDFProps {
    result: QAAnalysisResult;
    fileName: string;
}

export default function QAReportPDF({ result, fileName }: QAReportPDFProps) {
    
    const generatePDF = () => {
        const doc = new jsPDF();
        const pageWidth = doc.internal.pageSize.getWidth();
        const pageHeight = doc.internal.pageSize.getHeight();
        
        // Configurações de cores
        const primaryColor: [number, number, number] = [0, 124, 186]; // Azul Comgás
        const secondaryColor: [number, number, number] = [1, 197, 95]; // Verde Comgás
        const grayColor: [number, number, number] = [108, 117, 125];
        const lightGray: [number, number, number] = [248, 249, 250];
        
        let yPosition = 20;
        
        // CABEÇALHO
        doc.setFillColor(...primaryColor);
        doc.rect(0, 0, pageWidth, 40, 'F');
        
        // Logo/Título
        doc.setTextColor(255, 255, 255);
        doc.setFontSize(24);
        doc.setFont('helvetica', 'bold');
        doc.text('COMGÁS', 20, 25);
        
        doc.setFontSize(14);
        doc.setFont('helvetica', 'normal');
        doc.text('Relatório de Análise de Qualidade', 20, 33);
        
        // Data do relatório
        doc.setFontSize(10);
        const currentDate = new Date().toLocaleDateString('pt-BR', {
            year: 'numeric',
            month: 'long', 
            day: 'numeric',
            hour: '2-digit',
            minute: '2-digit'
        });
        const dateText = `Gerado em: ${currentDate}`;
        const dateWidth = doc.getTextWidth(dateText);
        doc.text(dateText, pageWidth - dateWidth - 10, 15);
        
        yPosition = 55;
        
        // INFORMAÇÕES GERAIS
        doc.setFillColor(...lightGray);
        doc.rect(10, yPosition, pageWidth - 20, 25, 'F');
        
        doc.setTextColor(0, 0, 0);
        doc.setFontSize(14);
        doc.setFont('helvetica', 'bold');
        doc.text('Informações Gerais', 15, yPosition + 8);
        
        doc.setFontSize(10);
        doc.setFont('helvetica', 'normal');
        
        // Primeira linha de informações
        doc.text(`ID do Atendimento: ${result.id.substring(0, 25)}...`, 15, yPosition + 16);
        doc.text(`Cliente: ${result.id_cliente}`, 15, yPosition + 22);
        
        // Segunda linha de informações (lado direito)
        const formattedDate = new Date(result.date).toLocaleDateString('pt-BR');
        doc.text(`Atendente: ${result.id_atendente}`, pageWidth/2 + 10, yPosition + 16);
        doc.text(`Data: ${formattedDate}`, pageWidth/2 + 10, yPosition + 22);
        
        yPosition += 35;
        
        // RESUMO EXECUTIVO
        doc.setFillColor(...secondaryColor);
        doc.rect(10, yPosition, pageWidth - 20, 8, 'F');
        
        doc.setTextColor(255, 255, 255);
        doc.setFontSize(12);
        doc.setFont('helvetica', 'bold');
        doc.text('RESUMO EXECUTIVO', 15, yPosition + 6);
        
        yPosition += 18;
        
        // Cards de métricas - ajustando posicionamento
        const cardWidth = (pageWidth - 60) / 3;
        const cardSpacing = 10;
        
        // Card Atendidos
        doc.setFillColor(40, 167, 69);
        doc.rect(15, yPosition, cardWidth, 25, 'F');
        doc.setTextColor(255, 255, 255);
        doc.setFontSize(18);
        doc.setFont('helvetica', 'bold');
        const atendidosText = result.atendidos.toString();
        const atendidosWidth = doc.getTextWidth(atendidosText);
        doc.text(atendidosText, 15 + (cardWidth - atendidosWidth) / 2, yPosition + 12);
        doc.setFontSize(7);
        doc.text('CRITÉRIOS ATENDIDOS', 15 + (cardWidth - doc.getTextWidth('CRITÉRIOS ATENDIDOS')) / 2, yPosition + 20);
        
        // Card Não Atendidos
        const card2X = 15 + cardWidth + cardSpacing;
        doc.setFillColor(220, 53, 69);
        doc.rect(card2X, yPosition, cardWidth, 25, 'F');
        doc.setTextColor(255, 255, 255);
        doc.setFontSize(18);
        doc.setFont('helvetica', 'bold');
        const naoAtendidosText = result.nao_atendidos.toString();
        const naoAtendidosWidth = doc.getTextWidth(naoAtendidosText);
        doc.text(naoAtendidosText, card2X + (cardWidth - naoAtendidosWidth) / 2, yPosition + 12);
        doc.setFontSize(7);
        doc.text('CRITÉRIOS NÃO ATENDIDOS', card2X + (cardWidth - doc.getTextWidth('CRITÉRIOS NÃO ATENDIDOS')) / 2, yPosition + 20);
        
        // Card Não Aplicáveis
        const card3X = card2X + cardWidth + cardSpacing;
        doc.setFillColor(...grayColor);
        doc.rect(card3X, yPosition, cardWidth, 25, 'F');
        doc.setTextColor(255, 255, 255);
        doc.setFontSize(18);
        doc.setFont('helvetica', 'bold');
        const naoAplicaveisText = result.nao_aplicaveis.toString();
        const naoAplicaveisWidth = doc.getTextWidth(naoAplicaveisText);
        doc.text(naoAplicaveisText, card3X + (cardWidth - naoAplicaveisWidth) / 2, yPosition + 12);
        doc.setFontSize(7);
        doc.text('CRITÉRIOS N/A', card3X + (cardWidth - doc.getTextWidth('CRITÉRIOS N/A')) / 2, yPosition + 20);
        
        yPosition += 35;
        
        // Percentual de conformidade
        const totalAplicaveis = result.atendidos + result.nao_atendidos;
        const percentualConformidade = totalAplicaveis > 0 ? Math.round((result.atendidos / totalAplicaveis) * 100) : 0;
        
        doc.setTextColor(0, 0, 0);
        doc.setFontSize(14);
        doc.setFont('helvetica', 'bold');
        doc.text(`Índice de Conformidade: ${percentualConformidade}%`, 15, yPosition + 10);
        
        // Barra de progresso
        const barWidth = 100;
        const barHeight = 8;
        const fillWidth = (percentualConformidade / 100) * barWidth;
        
        doc.setFillColor(233, 236, 239);
        doc.rect(15, yPosition + 15, barWidth, barHeight, 'F');
        
        const barColor: [number, number, number] = percentualConformidade >= 80 ? [40, 167, 69] : 
                        percentualConformidade >= 60 ? [255, 193, 7] : [220, 53, 69];
        doc.setFillColor(...barColor);
        doc.rect(15, yPosition + 15, fillWidth, barHeight, 'F');
        
        yPosition += 35;
        
        // DETALHAMENTO DOS CRITÉRIOS
        doc.setFillColor(...primaryColor);
        doc.rect(10, yPosition, pageWidth - 20, 8, 'F');
        
        doc.setTextColor(255, 255, 255);
        doc.setFontSize(12);
        doc.setFont('helvetica', 'bold');
        doc.text('DETALHAMENTO DOS CRITÉRIOS', 15, yPosition + 6);
        
        yPosition += 18;
        
        // Tabela de critérios - melhorando o layout
        const tableHeaders = ['Critério', 'Status', 'Justificativa'];
        const colWidths = [80, 25, 75]; // Ajustando larguras das colunas
        
        // Cabeçalho da tabela
        doc.setFillColor(52, 58, 64);
        doc.rect(10, yPosition, pageWidth - 20, 12, 'F');
        
        doc.setTextColor(255, 255, 255);
        doc.setFontSize(9);
        doc.setFont('helvetica', 'bold');
        
        let xPos = 15;
        tableHeaders.forEach((header, index) => {
            doc.text(header, xPos, yPosition + 8);
            xPos += colWidths[index];
        });
        
        yPosition += 18;
        
        // Linhas da tabela - melhorando renderização
        result.resultados.forEach((criterio, index) => {
            // Verificar se precisa de nova página
            if (yPosition > pageHeight - 60) {
                doc.addPage();
                yPosition = 20;
            }
            
            const rowHeight = 15;
            
            // Cor de fundo alternada
            if (index % 2 === 0) {
                doc.setFillColor(248, 249, 250);
                doc.rect(10, yPosition - 3, pageWidth - 20, rowHeight, 'F');
            }
            
            doc.setTextColor(0, 0, 0);
            doc.setFontSize(8);
            doc.setFont('helvetica', 'normal');
            
            let xPos = 15;
            
            // Critério (com quebra de linha se necessário)
            const criterioLines = doc.splitTextToSize(criterio.descricao, colWidths[0] - 5);
            if (criterioLines.length > 2) {
                // Se muito longo, trunca e adiciona "..."
                const truncatedText = criterio.descricao.substring(0, 60) + "...";
                doc.text(truncatedText, xPos, yPosition + 6);
            } else {
                doc.text(criterioLines, xPos, yPosition + 6);
            }
            xPos += colWidths[0];
            
            // Status com cor
            const statusColor: [number, number, number] = criterio.status === 'Atendido' ? [40, 167, 69] : 
                               criterio.status === 'Não Atendido' ? [220, 53, 69] : grayColor;
            doc.setTextColor(...statusColor);
            doc.setFont('helvetica', 'bold');
            doc.text(criterio.status, xPos, yPosition + 6);
            xPos += colWidths[1];
            
            // Justificativa
            doc.setTextColor(0, 0, 0);
            doc.setFont('helvetica', 'normal');
            const justificativaLines = doc.splitTextToSize(criterio.justificativa, colWidths[2] - 5);
            if (justificativaLines.length > 2) {
                // Se muito longo, trunca e adiciona "..."
                const truncatedJustificativa = criterio.justificativa.substring(0, 50) + "...";
                doc.text(truncatedJustificativa, xPos, yPosition + 6);
            } else {
                doc.text(justificativaLines, xPos, yPosition + 6);
            }
            
            yPosition += rowHeight;
        });
        
        // RODAPÉ - melhorando posicionamento
        const footerY = pageHeight - 25;
        
        doc.setFillColor(...primaryColor);
        doc.rect(0, footerY, pageWidth, 25, 'F');
        
        doc.setTextColor(255, 255, 255);
        doc.setFontSize(8);
        doc.setFont('helvetica', 'normal');
        doc.text('Este relatório foi gerado automaticamente pelo sistema de análise de qualidade da Comgás', 15, footerY + 8);
        
        const truncatedFileName = fileName.length > 50 ? fileName.substring(0, 50) + "..." : fileName;
        doc.text(`Arquivo de origem: ${truncatedFileName}`, 15, footerY + 15);
        
        const pageNumberText = `Página 1 de 1`;
        const pageNumberWidth = doc.getTextWidth(pageNumberText);
        doc.text(pageNumberText, pageWidth - pageNumberWidth - 15, footerY + 8);
        
        // Salvar o PDF
        const pdfFileName = `relatorio_qa_${fileName.replace(/\.[^/.]+$/, "")}_${new Date().toISOString().slice(0, 10)}.pdf`;
        doc.save(pdfFileName);
    };

    return (
        <div className="mt-3 p-3 rounded-lg border" style={{ 
            backgroundColor: 'rgba(var(--brand-primary), 0.1)', 
            borderColor: 'rgba(var(--brand-primary), 0.3)' 
        }}>
            <div className="flex items-center justify-between mb-2">
                <h4 className="text-sm font-semibold" style={{ color: 'rgb(var(--color-text))' }}>
                    Análise de QA Concluída
                </h4>
                <button
                    onClick={generatePDF}
                    className="flex items-center gap-2 px-3 py-1 rounded-lg text-sm font-medium text-white transition-colors"
                    style={{ backgroundColor: 'rgb(var(--brand-primary))' }}
                    title="Baixar relatório em PDF"
                >
                    <FileText className="w-4 h-4" />
                    Baixar Relatório
                </button>
            </div>
            
            <div className="text-xs space-y-1" style={{ color: 'rgb(var(--color-muted))' }}>
                <div><strong>ID do Cliente:</strong> {result.id_cliente}</div>
                <div><strong>Critérios Atendidos:</strong> {result.atendidos}</div>
                <div><strong>Não Atendidos:</strong> {result.nao_atendidos}</div>
                <div><strong>Total de Critérios:</strong> {result.resultados.length}</div>
            </div>
        </div>
    );
}
