'use client';

import React, { useCallback, useMemo, useState } from 'react';
import GeneralReportPDF from './GeneralReportPDF';
import { RAGReportContent } from '@/types/chat';

interface RAGReportProps {
    report: RAGReportContent;
    className?: string;
}

const formatScore = (score?: number | null) => {
    if (score === undefined || score === null || Number.isNaN(score)) {
        return null;
    }
    const normalized = score <= 1 ? score * 100 : score;
    return normalized.toFixed(1);
};

const formatDuration = (seconds?: number | null) => {
    if (seconds === undefined || seconds === null) {
        return null;
    }
    const value = typeof seconds === 'string' ? parseFloat(seconds) : seconds;
    if (Number.isNaN(value)) {
        return null;
    }
    const mins = Math.floor(value / 60);
    const secs = Math.round(value % 60);
    return `${mins}m ${secs}s`;
};

const formatDateTime = (iso?: string | null) => {
    if (!iso) {
        return null;
    }
    const date = new Date(iso);
    if (Number.isNaN(date.getTime())) {
        return null;
    }
    return date.toLocaleString('pt-BR', { dateStyle: 'short', timeStyle: 'short' });
};

export function RAGReport({ report, className = '' }: RAGReportProps) {
    const [downloading, setDownloading] = useState(false);
    const [downloadError, setDownloadError] = useState<string | null>(null);

    const formattedGeneratedAt = useMemo(() => formatDateTime(report.generatedAt), [report.generatedAt]);

    const resolvedFilename = useMemo(() => {
        const base = report.filename || (report.type === 'pdf_general' ? 'relatorio_geral' : 'relatorio_individual');
        return base.endsWith('.pdf') ? base : `${base}.pdf`;
    }, [report.filename, report.type]);

    const formatReportContent = useCallback((content: string) => {
        const lines = content.split('\n');
        const elements: React.ReactNode[] = [];

        lines.forEach((line, index) => {
            if (line.trim() === '') {
                elements.push(<br key={`br-${index}`} />);
                return;
            }

            if (/\*\*(.*?)\*\*/.test(line)) {
                const formatted = line.replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>');
                elements.push(
                    <div
                        key={`strong-${index}`}
                        className="font-semibold text-gray-800 mb-1"
                        dangerouslySetInnerHTML={{ __html: formatted }}
                    />
                );
                return;
            }

            if (line.trim().startsWith('•')) {
                const bulletText = line.replace(/^•\s*/, '');
                elements.push(
                    <div key={`bullet-${index}`} className="flex items-start ml-4 mb-1">
                        <span className="text-blue-600 mr-2">•</span>
                        <span className="text-gray-700">{bulletText}</span>
                    </div>
                );
                return;
            }

            elements.push(
                <div key={`line-${index}`} className="text-gray-700 mb-1">
                    {line}
                </div>
            );
        });

        return elements;
    }, []);

    const getReportIcon = () => {
        switch (report.type) {
            case 'pdf_general':
                return '📊';
            case 'pdf_individual':
                return '📋';
            default:
                return '📄';
        }
    };

    const getReportTitle = () => {
        if (report.title) {
            return report.title;
        }
        return report.type === 'pdf_general' ? 'Relatório Geral do Sistema' : 'Relatório Individual da Ligação';
    };

    const getBorderColor = () => {
        switch (report.type) {
            case 'pdf_general':
                return 'border-blue-200 bg-blue-50';
            case 'pdf_individual':
                return 'border-green-200 bg-green-50';
            default:
                return 'border-gray-200 bg-gray-50';
        }
    };

    const handleDownload = useCallback(async () => {
        if (!report.downloadUrl) {
            return;
        }

        setDownloadError(null);
        setDownloading(true);

        try {
            const response = await fetch(report.downloadUrl, { cache: 'no-store' });
            if (!response.ok) {
                throw new Error(`Erro ${response.status} ao baixar PDF`);
            }

            const blob = await response.blob();
            const url = window.URL.createObjectURL(blob);
            const link = document.createElement('a');

            const disposition = response.headers.get('content-disposition');
            const dispositionName = disposition?.match(/filename="?([^";]+)"?/i)?.[1];
            const filename = dispositionName || resolvedFilename;

            link.href = url;
            link.download = filename;
            document.body.appendChild(link);
            link.click();
            document.body.removeChild(link);
            window.URL.revokeObjectURL(url);
        } catch (error) {
            console.error('Erro ao baixar relatório PDF', error);
            setDownloadError(error instanceof Error ? error.message : 'Erro desconhecido ao baixar PDF');
        } finally {
            setDownloading(false);
        }
    }, [report.downloadUrl, resolvedFilename]);

    const totalCalls = report.data?.totalCalls ?? null;
    const avgScore = formatScore(report.data?.avgScore ?? null);
    const avgDuration = formatDuration(report.data?.avgDuration ?? null);

    const distributionItems = useMemo(() => {
        if (report.type !== 'pdf_general') {
            return [];
        }
        const buckets = report.data?.scoreBuckets ?? {};
        const legacy = report.data?.scoreDistribution ?? {};
        return [
            {
                key: 'excellent',
                label: 'Excelente (90-100%)',
                value: buckets.excellent ?? legacy.high,
                color: 'text-emerald-600'
            },
            {
                key: 'good',
                label: 'Boa (70-89%)',
                value: buckets.good ?? legacy.medium,
                color: 'text-blue-600'
            },
            {
                key: 'fair',
                label: 'Regular (50-69%)',
                value: buckets.fair,
                color: 'text-amber-600'
            },
            {
                key: 'poor',
                label: 'Crítica (0-49%)',
                value: buckets.poor ?? legacy.low,
                color: 'text-red-600'
            }
        ].filter(item => item.value !== undefined && item.value !== null);
    }, [report.data, report.type]);

    const computePercentage = useCallback((value?: number | null) => {
        if (!totalCalls || totalCalls <= 0 || value === undefined || value === null) {
            return null;
        }
        return ((value / totalCalls) * 100).toFixed(1);
    }, [totalCalls]);

    const individualScore = formatScore(report.data?.individualScore ?? null);
    const qaSummary = report.data?.qaResults;

    return (
        <div className={`border rounded-lg p-4 mt-3 ${getBorderColor()} ${className}`} style={{ backgroundColor: 'rgb(var(--surface-1))' }}>
            <div className="mb-3 pb-2" style={{ borderBottom: '1px solid rgba(0,0,0,.08)' }}>
                <div className="flex items-center">
                    <span className="text-2xl mr-2">{getReportIcon()}</span>
                    <h3 className="font-bold text-lg" style={{ color: 'rgb(var(--color-text))' }}>
                        {getReportTitle()}
                    </h3>
                </div>
                {formattedGeneratedAt && (
                    <div className="text-xs mt-1" style={{ color: 'rgb(var(--color-muted))' }}>Gerado em {formattedGeneratedAt}</div>
                )}
            </div>

            <div className="space-y-1" style={{ color: 'rgb(var(--color-text))' }}>
                {formatReportContent(report.content)}
            </div>

            {report.type === 'pdf_general' && (totalCalls !== null || avgScore || avgDuration || distributionItems.length > 0) && (
                <div className="mt-4 space-y-3 text-sm">
                    <div className="grid grid-cols-1 sm:grid-cols-3 gap-3">
                        {totalCalls !== null && (
                            <div className="p-3 rounded border" style={{ backgroundColor: 'rgb(var(--surface-2))', borderColor: 'rgba(0,0,0,.08)' }}>
                                <div className="font-semibold text-xs uppercase" style={{ color: 'rgb(var(--brand-primary))' }}>Total de Ligações</div>
                                <div className="text-xl font-bold" style={{ color: 'rgb(var(--color-text))' }}>{totalCalls}</div>
                            </div>
                        )}
                        {avgScore && (
                            <div className="p-3 rounded border" style={{ backgroundColor: 'rgb(var(--surface-2))', borderColor: 'rgba(0,0,0,.08)' }}>
                                <div className="font-semibold text-xs uppercase" style={{ color: 'rgb(var(--brand-secondary))' }}>Score Médio</div>
                                <div className="text-xl font-bold" style={{ color: 'rgb(var(--color-text))' }}>{avgScore}</div>
                            </div>
                        )}
                        {avgDuration && (
                            <div className="p-3 rounded border" style={{ backgroundColor: 'rgb(var(--surface-2))', borderColor: 'rgba(0,0,0,.08)' }}>
                                <div className="font-semibold text-xs uppercase" style={{ color: 'rgb(var(--color-muted))' }}>Duração Média</div>
                                <div className="text-xl font-bold" style={{ color: 'rgb(var(--color-text))' }}>{avgDuration}</div>
                            </div>
                        )}
                    </div>

                    {distributionItems.length > 0 && (
                        <div className="p-3 rounded border" style={{ backgroundColor: 'rgb(var(--surface-2))', borderColor: 'rgba(0,0,0,.08)' }}>
                            <div className="font-semibold text-xs uppercase mb-2" style={{ color: 'rgb(var(--color-muted))' }}>Distribuição de Qualidade</div>
                            <div className="space-y-2">
                                {distributionItems.map(item => (
                                    <div key={item.key} className="flex justify-between text-sm" style={{ color: 'rgb(var(--color-text))' }}>
                                        <span className="font-medium" style={{ color: 'rgb(var(--color-muted))' }}>{item.label}</span>
                                        <span className="font-semibold">
                                            {item.value}
                                            {computePercentage(item.value) && (
                                                <span className="font-normal ml-1" style={{ color: 'rgb(var(--color-muted))' }}>({computePercentage(item.value)}%)</span>
                                            )}
                                        </span>
                                    </div>
                                ))}
                            </div>
                        </div>
                    )}
                </div>
            )}

            {report.type === 'pdf_individual' && (
                <div className="mt-4 space-y-3 text-sm">
                    {report.data?.callId && (
                        <div className="bg-white p-3 rounded border">
                            <div className="text-xs text-gray-500 uppercase mb-1">ID da Ligação</div>
                            <div className="font-mono text-sm break-all text-gray-800">{report.data.callId}</div>
                        </div>
                    )}

                    <div className="grid grid-cols-1 sm:grid-cols-3 gap-3">
                        {individualScore && (
                            <div className="bg-white p-3 rounded border">
                                <div className="font-semibold text-green-600 text-xs uppercase">Score da Ligação</div>
                                <div className="text-xl font-bold text-gray-800">{individualScore}</div>
                            </div>
                        )}
                        {report.data?.createdAt && (
                            <div className="bg-white p-3 rounded border">
                                <div className="font-semibold text-blue-600 text-xs uppercase">Data da Análise</div>
                                <div className="text-sm text-gray-800">{formatDateTime(report.data.createdAt) || report.data.createdAt}</div>
                            </div>
                        )}
                        {qaSummary && (
                            <div className="bg-white p-3 rounded border">
                                <div className="font-semibold text-purple-600 text-xs uppercase">Critérios QA</div>
                                <div className="text-sm text-gray-800 space-y-1">
                                    <div>✅ {qaSummary.atendidos ?? 0} atendidos</div>
                                    <div>❌ {qaSummary.naoAtendidos ?? 0} não atendidos</div>
                                    <div>➖ {qaSummary.naoAplicaveis ?? 0} não aplicáveis</div>
                                </div>
                            </div>
                        )}
                    </div>
                </div>
            )}

            {report.type !== 'pdf_general' && report.downloadUrl && (
                <div className="mt-4 pt-3" style={{ borderTop: '1px solid rgba(0,0,0,.08)' }}>
                    <div className="flex flex-col md:flex-row md:items-center md:justify-between gap-3">
                        <button
                            type="button"
                            onClick={handleDownload}
                            disabled={downloading}
                            className={`inline-flex items-center justify-center px-4 py-2 rounded-md text-sm font-semibold text-white transition-colors ${downloading ? 'cursor-not-allowed' : ''}`}
                            style={{ backgroundColor: 'rgb(var(--brand-primary))' }}
                        >
                            {downloading ? 'Baixando...' : 'Baixar PDF'}
                        </button>
                        <div className="text-xs" style={{ color: 'rgb(var(--color-muted))' }}>
                            {formattedGeneratedAt ? `Gerado em ${formattedGeneratedAt}` : 'Gerado automaticamente pelo sistema RAG'}
                        </div>
                    </div>
                    {downloadError && (
                        <div className="text-xs mt-2" style={{ color: '#dc2626' }}>{downloadError}</div>
                    )}
                </div>
            )}

            {report.type === 'pdf_general' && (
                <div className="mt-3 flex items-center gap-2">
                    <GeneralReportPDF report={report} />
                </div>
            )}

            <div className="mt-3 pt-2 text-xs text-right" style={{ color: 'rgb(var(--color-muted))', borderTop: '1px solid rgba(0,0,0,.08)' }}>
                Relatório gerado via sistema RAG
            </div>
        </div>
    );
}

export default RAGReport;