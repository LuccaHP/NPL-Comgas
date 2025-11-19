'use client';

import { QAAnalysisResult } from '@/types/chat';
import { Download } from 'lucide-react';

interface AudioResultDownloadProps {
    result: QAAnalysisResult;
    fileName: string;
}

export default function AudioResultDownload({ result, fileName }: AudioResultDownloadProps) {
    const downloadJSON = () => {
        const jsonString = JSON.stringify(result, null, 2);
        const blob = new Blob([jsonString], { type: 'application/json' });
        const url = URL.createObjectURL(blob);
        
        const link = document.createElement('a');
        link.href = url;
        link.download = `qa_analysis_${fileName.replace(/\.[^/.]+$/, "")}.json`;
        document.body.appendChild(link);
        link.click();
        document.body.removeChild(link);
        URL.revokeObjectURL(url);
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
                    onClick={downloadJSON}
                    className="flex items-center gap-2 px-3 py-1 rounded-lg text-sm font-medium text-white transition-colors"
                    style={{ backgroundColor: 'rgb(var(--brand-primary))' }}
                    title="Baixar resultado em JSON"
                >
                    <Download className="w-4 h-4" />
                    Baixar JSON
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
