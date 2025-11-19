'use client';

import { FileText } from 'lucide-react';
import jsPDF from 'jspdf';
import { RAGReportContent } from '@/types/chat';

interface GeneralReportPDFProps {
    report: RAGReportContent;
}

export default function GeneralReportPDF({ report }: GeneralReportPDFProps) {
    const generatePDF = () => {
        const doc = new jsPDF();
        const pageWidth = doc.internal.pageSize.getWidth();
        const pageHeight = doc.internal.pageSize.getHeight();

        const primary: [number, number, number] = [0, 124, 186];
        const secondary: [number, number, number] = [1, 197, 95];
        const dark: [number, number, number] = [52, 53, 65];
        const muted: [number, number, number] = [108, 117, 125];
        const light: [number, number, number] = [248, 249, 250];

        // Header band
        doc.setFillColor(...primary);
        doc.rect(0, 0, pageWidth, 40, 'F');
        doc.setTextColor(255, 255, 255);
        doc.setFontSize(22);
        doc.setFont('helvetica', 'bold');
        doc.text('COMGÁS', 15, 25);
        doc.setFontSize(12);
        doc.setFont('helvetica', 'normal');
        doc.text('Relatório Geral — Qualidade de Atendimento', 15, 33);

        // Meta line (right)
        doc.setFontSize(9);
        const when = report.generatedAt ? new Date(report.generatedAt) : new Date();
        const whenStr = when.toLocaleString('pt-BR', { dateStyle: 'short', timeStyle: 'short' });
        const rightText = `Gerado em ${whenStr}`;
        const rightWidth = doc.getTextWidth(rightText);
        doc.text(rightText, pageWidth - rightWidth - 10, 15);

        let y = 52;

        // Summary panel
        doc.setFillColor(...light);
        doc.rect(10, y, pageWidth - 20, 24, 'F');
        doc.setTextColor(0, 0, 0);
        doc.setFont('helvetica', 'bold');
        doc.setFontSize(12);
        doc.text('Resumo Executivo', 15, y + 8);
        doc.setFont('helvetica', 'normal');
        doc.setFontSize(9);
        doc.setTextColor(...muted);
        const summary = (report.content || '').split('\n').find(l => l.trim());
        doc.text(summary ? summary.slice(0, 90) + (summary.length > 90 ? '...' : '') : 'Análise consolidada do período.', 15, y + 16);

        y += 32;

        // KPI cards
        const cardW = (pageWidth - 30) / 3;
        const cardH = 26;
        const cards = [
            { label: 'Total de Ligações', value: String(report.data?.totalCalls ?? '-'), color: secondary },
            { label: 'Score Médio', value: (report.data?.avgScore ?? null) !== null ? `${(report.data!.avgScore! <= 1 ? report.data!.avgScore! * 100 : report.data!.avgScore!).toFixed(1)}%` : '-', color: primary },
            { label: 'Duração Média', value: (() => { const s = report.data?.avgDuration; if (s == null) return '-'; const v = typeof s === 'string' ? parseFloat(s) : s; const m = Math.floor(v / 60); const sec = Math.round(v % 60); return `${m}m ${sec}s`; })(), color: dark },
        ];

        cards.forEach((c, i) => {
            const x = 10 + i * (cardW + 5);
            doc.setFillColor(...light);
            doc.rect(x, y, cardW, cardH, 'F');
            doc.setDrawColor(230, 230, 230);
            doc.rect(x, y, cardW, cardH);

            doc.setFont('helvetica', 'bold');
            doc.setFontSize(10);
            doc.setTextColor(...c.color);
            doc.text(c.label, x + 6, y + 9);
            doc.setTextColor(0, 0, 0);
            doc.setFontSize(16);
            const tw = doc.getTextWidth(c.value);
            doc.text(c.value, x + cardW - tw - 6, y + 18);
        });

        y += cardH + 12;

        // Distribution section
        doc.setFillColor(...primary);
        doc.rect(10, y, pageWidth - 20, 8, 'F');
        doc.setTextColor(255, 255, 255);
        doc.setFont('helvetica', 'bold');
        doc.setFontSize(11);
        doc.text('Distribuição de Qualidade', 15, y + 6);

        y += 16;
        const dist = report.data?.scoreBuckets ?? report.data?.scoreDistribution ?? {} as any;
        const items = [
            { label: 'Excelente (90-100%)', value: dist.excellent ?? dist.high, color: [40, 167, 69] as [number, number, number] },
            { label: 'Boa (70-89%)', value: dist.good ?? dist.medium, color: [59, 130, 246] as [number, number, number] },
            { label: 'Regular (50-69%)', value: dist.fair, color: [245, 158, 11] as [number, number, number] },
            { label: 'Crítica (0-49%)', value: dist.poor ?? dist.low, color: [220, 38, 38] as [number, number, number] },
        ].filter(i => i.value !== undefined && i.value !== null);

        const barMaxW = pageWidth - 50;
        const total = report.data?.totalCalls ?? items.reduce((a, b) => a + (b.value || 0), 0);
        items.forEach((row, idx) => {
            const rowY = y + idx * 12;
            // label
            doc.setFontSize(9);
            doc.setTextColor(...muted);
            doc.text(row.label, 15, rowY + 4);
            // bar
            const percent = total > 0 ? (row.value / total) : 0;
            const width = percent * barMaxW;
            doc.setFillColor(233, 236, 239);
            doc.rect(15, rowY + 6, barMaxW, 5, 'F');
            doc.setFillColor(...row.color);
            doc.rect(15, rowY + 6, width, 5, 'F');
            // value
            doc.setTextColor(0, 0, 0);
            const valText = `${row.value}${total ? ` (${(percent * 100).toFixed(1)}%)` : ''}`;
            const vw = doc.getTextWidth(valText);
            doc.text(valText, 15 + barMaxW - vw, rowY + 5);
        });

        // Footer
        const footerY = pageHeight - 18;
        doc.setDrawColor(230, 230, 230);
        doc.line(10, footerY - 6, pageWidth - 10, footerY - 6);
        doc.setTextColor(...muted);
        doc.setFontSize(8);
        doc.text('Relatório consolidado do sistema de análise RAG — Comgás', 12, footerY);

        const filename = (report.filename && report.filename.endsWith('.pdf')) ? report.filename : 'relatorio_geral.pdf';
        doc.save(filename);
    };

    return (
        <button
            onClick={generatePDF}
            className="inline-flex items-center gap-2 px-3 py-2 rounded-md text-sm font-medium text-white"
            style={{ backgroundColor: 'rgb(var(--brand-primary))' }}
        >
            <FileText className="w-4 h-4" />
            Baixar PDF
        </button>
    );
}


