'use client';

import React, { useState } from 'react';
import { TrendingUp, Hash, Clock, Award } from 'lucide-react';

export interface DashboardStats {
    totalCalls: number;
    averageScore: number; // 0..100
    averageDurationSec: number;
    mostRepeatedWords: Array<{ word: string; count: number }>;
    sentimentOverTime: Array<{ date: string; score: number }>; // 0..100
    callsPerDay: Array<{ date: string; count: number }>;
}

export default function DashboardView({ data, isLoading = false }: { data: DashboardStats; isLoading?: boolean }) {
    const topWords = data.mostRepeatedWords.slice(0, 8);
    
    // Add data validation indicator
    const hasRealData = data.totalCalls > 0;
    
    if (isLoading) {
        return (
            <div className="flex-1 min-h-0 p-4 sm:p-6 space-y-4 pb-8">
                <div className="flex items-center justify-between">
                    <h1 className="text-xl font-semibold" style={{ color: 'rgb(var(--color-text))' }}>Dashboard de Transcrições</h1>
                    <span className="text-xs px-2 py-1 rounded animate-pulse" style={{ backgroundColor: 'rgba(0,124,186,0.1)', color: 'rgb(0,124,186)' }}>
                        ⟳ Carregando...
                    </span>
                </div>
                <LoadingSkeleton />
            </div>
        );
    }
    
    return (
        <div className="flex-1 min-h-0 p-4 sm:p-6 space-y-4 pb-8">
            <div className="flex items-center justify-between">
                <h1 className="text-xl font-semibold" style={{ color: 'rgb(var(--color-text))' }}>Dashboard de Transcrições</h1>
                {hasRealData && (
                    <span className="text-xs px-2 py-1 rounded" style={{ backgroundColor: 'rgba(1,197,95,0.1)', color: 'rgb(1,197,95)' }}>
                        ● Dados reais
                    </span>
                )}
                {!hasRealData && (
                    <span className="text-xs px-2 py-1 rounded" style={{ backgroundColor: 'rgba(255,165,0,0.1)', color: 'rgb(255,165,0)' }}>
                        ⚠ Sem dados
                    </span>
                )}
            </div>

            {/* Linha 1: duas colunas principais */}
            <div className="grid grid-cols-1 xl:grid-cols-3 gap-4">
                {/* Coluna esquerda grande: barras verticais */}
                <section className="xl:col-span-2 rounded-xl p-4 shadow-sm border" style={{ backgroundColor: 'rgb(var(--surface-1))', borderColor: 'rgba(0,0,0,.08)', overflow: 'visible' }}>
                    <Header title="Chamadas por dia (últimos 30 dias)" subtitle={`${data.callsPerDay.length} dias com dados`} />
                    <BarChart data={data.callsPerDay} height={260} />
                </section>

                {/* Coluna direita: gráfico de linha/área comparativa */}
                <section className="xl:col-span-1 rounded-xl p-4 shadow-sm border" style={{ backgroundColor: 'rgb(var(--surface-1))', borderColor: 'rgba(0,0,0,.08)', overflow: 'visible' }}>
                    <Header title="Score médio ao longo do tempo" subtitle="Últimos 30 dias" />
                    <LineChart data={data.sentimentOverTime} height={260} />
                </section>
            </div>

            {/* Linha 2: KPIs */}
            <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3">
                <StatCard title="Total de ligações" value={data.totalCalls.toLocaleString()} icon={<Hash className="w-5 h-5" />} />
                <StatCard title="Score médio" value={`${data.averageScore.toFixed(1)}%`} icon={<Award className="w-5 h-5" />} />
                <StatCard title="Duração média" value={formatDuration(data.averageDurationSec)} icon={<Clock className="w-5 h-5" />} />
                <StatCard title="Palavra mais dita" value={data.mostRepeatedWords[0]?.word ?? '-'} icon={<TrendingUp className="w-5 h-5" />} />
            </div>

            {/* Linha 3: Gauge + Palavras + Barras pequenas */}
            <div className="grid grid-cols-1 lg:grid-cols-3 gap-4">
                <section className="rounded-xl p-4 shadow-sm border" style={{ backgroundColor: 'rgb(var(--surface-1))', borderColor: 'rgba(0,0,0,.08)' }}>
                    <Header title="Score médio de qualidade" subtitle={`${data.totalCalls} ligações analisadas`} />
                    <div className="pt-2 pb-4">
                        <GaugeChart value={data.averageScore} height={240} />
                    </div>
                </section>

                <section className="rounded-xl p-4 shadow-sm border lg:col-span-1" style={{ backgroundColor: 'rgb(var(--surface-1))', borderColor: 'rgba(0,0,0,.08)' }}>
                    <Header title="Top palavras" subtitle={`${data.mostRepeatedWords.length} palavras únicas`} />
                    <HorizontalBars data={topWords} height={220} />
                </section>

                <section className="rounded-xl p-4 shadow-sm border lg:col-span-1" style={{ backgroundColor: 'rgb(var(--surface-1))', borderColor: 'rgba(0,0,0,.08)' }}>
                    <Header title="Últimos 8 dias" subtitle="Chamadas por dia" />
                    <MiniBars data={data.callsPerDay.slice(-8)} height={220} />
                </section>
            </div>
        </div>
    );
}

function Header({ title, subtitle, legend }: { title: string; subtitle?: string; legend?: Array<{ label: string; color: string }>; }) {
    return (
        <div className="mb-3 flex items-center gap-4 flex-wrap">
            <div>
                <h2 className="text-sm font-medium" style={{ color: 'rgb(var(--color-muted))' }}>{title}</h2>
                {subtitle && <div className="text-xs" style={{ color: 'rgb(var(--color-muted))' }}>{subtitle}</div>}
            </div>
            {legend && (
                <div className="ml-auto flex items-center gap-3 text-xs" style={{ color: 'rgb(var(--color-muted))' }}>
                    {legend.map((l, i) => (
                        <div key={i} className="flex items-center gap-1">
                            <span className="w-3 h-3 rounded-sm" style={{ backgroundColor: l.color }} />
                            <span>{l.label}</span>
                        </div>
                    ))}
                </div>
            )}
        </div>
    );
}

function StatCard({ title, value, icon }: { title: string; value: string; icon: React.ReactNode }) {
    return (
        <div className="rounded-xl p-4 shadow-sm border flex items-center gap-3" style={{ backgroundColor: 'rgb(var(--surface-1))', borderColor: 'rgba(0,0,0,.08)' }}>
            <div className="w-9 h-9 rounded-lg grid place-items-center" style={{ backgroundColor: 'rgb(var(--surface-2))', color: 'rgb(var(--color-text))' }}>{icon}</div>
            <div>
                <div className="text-xs" style={{ color: 'rgb(var(--color-muted))' }}>{title}</div>
                <div className="text-lg font-semibold" style={{ color: 'rgb(var(--color-text))' }}>{value}</div>
            </div>
        </div>
    );
}

function LineChart({ data, height = 260 }: { data: Array<{ date: string; score: number }>; height?: number }) {
    const [tooltip, setTooltip] = useState<{ x: number; y: number; data: { date: string; score: number } } | null>(null);
    const padding = 40;
    const width = 500;
    const innerW = width - padding * 2;
    const innerH = height - padding * 2;

    if (data.length === 0) {
        return (
            <div className="w-full flex items-center justify-center" style={{ height: `${height}px` }}>
                <p className="text-sm" style={{ color: 'rgb(var(--color-muted))' }}>Sem dados disponíveis</p>
            </div>
        );
    }

    const maxScore = Math.max(...data.map(d => d.score), 100);
    const minScore = Math.min(...data.map(d => d.score), 0);
    const scoreRange = maxScore - minScore || 1;

    const points = data.map((d, i) => {
        const x = padding + (i / Math.max(data.length - 1, 1)) * innerW;
        const y = padding + (1 - (d.score - minScore) / scoreRange) * innerH;
        return { x, y, data: d };
    });

    const pathD = points.map((p, i) => `${i === 0 ? 'M' : 'L'} ${p.x},${p.y}`).join(' ');

    return (
        <div className="w-full overflow-x-auto relative">
            <svg viewBox={`0 0 ${width} ${height}`} className="w-full" height={height}>
                {/* Grid lines */}
                {[0, 25, 50, 75, 100].map((val) => {
                    const y = padding + (1 - val / 100) * innerH;
                    return (
                        <g key={val}>
                            <line x1={padding} y1={y} x2={width - padding} y2={y} stroke="rgba(0,0,0,0.05)" strokeWidth={1} />
                            <text x={padding - 5} y={y + 4} textAnchor="end" style={{ fontSize: '10px', fill: 'rgb(var(--color-muted))' }}>{val}%</text>
                        </g>
                    );
                })}
                
                {/* Line path */}
                <path d={pathD} fill="none" stroke="rgb(0,124,186)" strokeWidth={2} />
                <path d={`${pathD} L ${points[points.length - 1].x},${height - padding} L ${points[0].x},${height - padding} Z`} fill="rgba(0,124,186,0.1)" />
                
                {/* Data points */}
                {points.map((p, i) => (
                    <circle
                        key={i}
                        cx={p.x}
                        cy={p.y}
                        r={4}
                        fill="rgb(0,124,186)"
                        stroke="white"
                        strokeWidth={2}
                        style={{ cursor: 'pointer' }}
                        onMouseEnter={() => setTooltip({ x: p.x, y: p.y, data: p.data })}
                        onMouseLeave={() => setTooltip(null)}
                    />
                ))}
                
                {/* Tooltip */}
                {tooltip && (
                    <g>
                        <rect x={tooltip.x + 10} y={tooltip.y - 35} width={100} height={30} rx={4} fill="rgba(0,0,0,0.8)" />
                        <text x={tooltip.x + 15} y={tooltip.y - 20} style={{ fontSize: '11px', fill: 'white' }}>{new Date(tooltip.data.date).toLocaleDateString('pt-BR')}</text>
                        <text x={tooltip.x + 15} y={tooltip.y - 8} style={{ fontSize: '12px', fill: 'white', fontWeight: 'bold' }}>{tooltip.data.score.toFixed(1)}%</text>
                    </g>
                )}
            </svg>
        </div>
    );
}

function BarChart({ data, height = 260 }: { data: Array<{ date: string; count: number }>; height?: number }) {
    const [hoveredIndex, setHoveredIndex] = useState<number | null>(null);
    const padding = 40;
    const width = 900;
    const innerW = width - padding * 2;
    const innerH = height - padding * 2;
    const gap = 8;
    const barW = data.length > 0 ? innerW / data.length - gap : 0;

    if (data.length === 0) {
        return (
            <div className="w-full flex items-center justify-center" style={{ height: `${height}px` }}>
                <p className="text-sm" style={{ color: 'rgb(var(--color-muted))' }}>Sem dados disponíveis</p>
            </div>
        );
    }

    const maxCount = Math.max(...data.map(d => d.count), 1);

    return (
        <div className="w-full overflow-x-auto relative">
            <svg viewBox={`0 0 ${width} ${height}`} className="w-full" height={height}>
                {/* Y-axis labels */}
                {[0, Math.floor(maxCount * 0.25), Math.floor(maxCount * 0.5), Math.floor(maxCount * 0.75), maxCount].map((val) => {
                    const y = height - padding - (val / maxCount) * innerH;
                    return (
                        <g key={val}>
                            <line x1={padding} y1={y} x2={width - padding} y2={y} stroke="rgba(0,0,0,0.05)" strokeWidth={1} />
                            <text x={padding - 5} y={y + 4} textAnchor="end" style={{ fontSize: '10px', fill: 'rgb(var(--color-muted))' }}>{val}</text>
                        </g>
                    );
                })}
                
                {data.map((d, i) => {
                    const x = padding + i * (barW + gap);
                    const h = (d.count / maxCount) * innerH;
                    const y = height - padding - h;
                    const isHovered = hoveredIndex === i;
                    
                    return (
                        <g key={i}>
                            <rect 
                                x={x} 
                                y={y} 
                                width={barW} 
                                height={h} 
                                rx={4} 
                                fill={isHovered ? "rgb(0,170,70)" : "rgb(1,197,95)"}
                                style={{ cursor: 'pointer', transition: 'fill 0.2s' }}
                                onMouseEnter={() => setHoveredIndex(i)}
                                onMouseLeave={() => setHoveredIndex(null)}
                            />
                            {isHovered && (
                                <>
                                    <rect x={x - 10} y={y - 40} width={barW + 20} height={35} rx={4} fill="rgba(0,0,0,0.8)" />
                                    <text x={x + barW / 2} y={y - 23} textAnchor="middle" style={{ fontSize: '10px', fill: 'white' }}>
                                        {new Date(d.date).toLocaleDateString('pt-BR', { day: '2-digit', month: '2-digit' })}
                                    </text>
                                    <text x={x + barW / 2} y={y - 10} textAnchor="middle" style={{ fontSize: '12px', fill: 'white', fontWeight: 'bold' }}>
                                        {d.count} chamadas
                                    </text>
                                </>
                            )}
                        </g>
                    );
                })}
            </svg>
        </div>
    );
}

function GaugeChart({ value, height = 200 }: { value: number; height?: number }) {
    const width = 320;
    const radius = 110;
    const cx = width / 2; const cy = radius + 16;
    const angle = Math.PI * (value / 100);
    const pointerX = cx + radius * Math.cos(Math.PI - angle);
    const pointerY = cy - radius * Math.sin(Math.PI - angle);

    const arcPath = describeArc(cx, cy, radius, 180, 0);
    
    // Color based on score
    const getColor = (score: number) => {
        if (score >= 80) return 'rgb(1,197,95)'; // Green
        if (score >= 60) return 'rgb(255,193,7)'; // Yellow
        if (score >= 40) return 'rgb(255,152,0)'; // Orange
        return 'rgb(244,67,54)'; // Red
    };

    return (
        <div className="w-full grid place-items-center">
            <svg viewBox={`0 0 ${width} ${height}`} preserveAspectRatio="xMidYMid meet" className="w-full max-w-sm" height={height}>
                <path d={arcPath} fill="none" stroke="#e5e7eb" strokeWidth={14} strokeLinecap="round" />
                <path d={arcPath} fill="none" stroke={getColor(value)} strokeWidth={14} strokeLinecap="round" strokeDasharray={`${(value / 100) * Math.PI * radius},${Math.PI * radius}`} />
                <line x1={cx} y1={cy} x2={pointerX} y2={pointerY} stroke={getColor(value)} strokeWidth={3} />
                <circle cx={cx} cy={cy} r={6} fill={getColor(value)} />
                <text x={cx} y={cy + 30} textAnchor="middle" style={{ fontSize: '24px', fill: 'rgb(var(--color-text))', fontWeight: 'bold' }}>{value.toFixed(1)}%</text>
                <text x={cx} y={cy + 48} textAnchor="middle" style={{ fontSize: '12px', fill: 'rgb(var(--color-muted))' }}>Qualidade Média</text>
            </svg>
        </div>
    );
}

function describeArc(cx: number, cy: number, r: number, start: number, end: number) {
    const startRadians = (Math.PI / 180) * start;
    const endRadians = (Math.PI / 180) * end;
    const startX = cx + r * Math.cos(startRadians);
    const startY = cy - r * Math.sin(startRadians);
    const endX = cx + r * Math.cos(endRadians);
    const endY = cy - r * Math.sin(endRadians);
    const largeArcFlag = end - start <= 180 ? '0' : '1';
    return `M ${startX} ${startY} A ${r} ${r} 0 ${largeArcFlag} 0 ${endX} ${endY}`;
}

function HorizontalBars({ data, height = 200 }: { data: Array<{ word: string; count: number }>; height?: number }) {
    const [hoveredIndex, setHoveredIndex] = useState<number | null>(null);
    const width = 500; const padding = 24; const barH = 18; const gap = 10;
    const max = data.length > 0 ? Math.max(...data.map(d => d.count)) : 1;
    const innerW = width - padding * 2;
    const totalH = padding * 2 + data.length * (barH + gap) - gap;

    if (data.length === 0) {
        return (
            <div className="w-full h-full flex items-center justify-center">
                <p className="text-sm" style={{ color: 'rgb(var(--color-muted))' }}>Sem dados disponíveis</p>
            </div>
        );
    }

    return (
        <div className="w-full overflow-x-auto">
            <svg viewBox={`0 0 ${width} ${Math.max(totalH, height)}`} className="w-full" height={height}>
                {data.map((d, i) => {
                    const w = (d.count / max) * innerW;
                    const y = padding + i * (barH + gap);
                    const isHovered = hoveredIndex === i;
                    
                    return (
                        <g key={i}>
                            <rect 
                                x={padding} 
                                y={y} 
                                width={w} 
                                height={barH} 
                                rx={4} 
                                fill={isHovered ? "rgb(0,150,220)" : "rgb(0,124,186)"}
                                style={{ cursor: 'pointer', transition: 'fill 0.2s' }}
                                onMouseEnter={() => setHoveredIndex(i)}
                                onMouseLeave={() => setHoveredIndex(null)}
                            />
                            <text x={padding + 6} y={y + barH - 5} style={{ fill: 'white', fontSize: '10px', fontWeight: isHovered ? 'bold' : 'normal' }}>{d.word}</text>
                            <text x={padding + w + 6} y={y + barH - 5} style={{ fill: 'rgb(var(--color-text))', fontSize: '10px', fontWeight: isHovered ? 'bold' : 'normal' }}>{d.count}x</text>
                        </g>
                    );
                })}
            </svg>
        </div>
    );
}

function MiniBars({ data, height = 180 }: { data: Array<{ date: string; count: number }>; height?: number }) {
    const [hoveredIndex, setHoveredIndex] = useState<number | null>(null);
    const padding = 24; const width = 360; const innerW = width - padding * 2; const innerH = height - padding * 2; const gap = 6;
    const barW = data.length > 0 ? innerW / data.length - gap : 0;
    
    if (data.length === 0) {
        return (
            <div className="w-full flex items-center justify-center" style={{ height: `${height}px` }}>
                <p className="text-sm" style={{ color: 'rgb(var(--color-muted))' }}>Sem dados disponíveis</p>
            </div>
        );
    }
    
    const maxCount = Math.max(...data.map(d => d.count), 1);
    
    return (
        <div className="w-full overflow-x-auto">
            <svg viewBox={`0 0 ${width} ${height}`} className="w-full" height={height}>
                {data.map((d, i) => {
                    const x = padding + i * (barW + gap);
                    const h = (d.count / maxCount) * innerH;
                    const y = height - padding - h;
                    const isHovered = hoveredIndex === i;
                    
                    return (
                        <g key={i}>
                            <rect 
                                x={x} 
                                y={y} 
                                width={barW} 
                                height={h} 
                                rx={4} 
                                fill={isHovered ? "rgb(0,150,220)" : "rgb(0,124,186)"}
                                style={{ cursor: 'pointer' }}
                                onMouseEnter={() => setHoveredIndex(i)}
                                onMouseLeave={() => setHoveredIndex(null)}
                            />
                            {isHovered && (
                                <>
                                    <rect x={x - 10} y={y - 35} width={barW + 20} height={30} rx={4} fill="rgba(0,0,0,0.8)" />
                                    <text x={x + barW / 2} y={y - 20} textAnchor="middle" style={{ fontSize: '9px', fill: 'white' }}>
                                        {new Date(d.date).toLocaleDateString('pt-BR', { day: '2-digit', month: 'short' })}
                                    </text>
                                    <text x={x + barW / 2} y={y - 10} textAnchor="middle" style={{ fontSize: '10px', fill: 'white', fontWeight: 'bold' }}>
                                        {d.count}
                                    </text>
                                </>
                            )}
                        </g>
                    );
                })}
            </svg>
        </div>
    );
}

function formatDuration(totalSec: number) {
    const m = Math.floor(totalSec / 60);
    const s = totalSec % 60;
    return `${m}m ${s}s`;
}

function LoadingSkeleton() {
    return (
        <div className="space-y-4">
            {/* Main charts row */}
            <div className="grid grid-cols-1 xl:grid-cols-3 gap-4">
                <div className="xl:col-span-2 rounded-xl p-4 shadow-sm border animate-pulse" style={{ backgroundColor: 'rgb(var(--surface-1))', borderColor: 'rgba(0,0,0,.08)', height: '320px' }}>
                    <div className="h-4 w-48 rounded" style={{ backgroundColor: 'rgba(0,0,0,.08)' }}></div>
                    <div className="h-3 w-32 rounded mt-2" style={{ backgroundColor: 'rgba(0,0,0,.05)' }}></div>
                </div>
                <div className="xl:col-span-1 rounded-xl p-4 shadow-sm border animate-pulse" style={{ backgroundColor: 'rgb(var(--surface-1))', borderColor: 'rgba(0,0,0,.08)', height: '320px' }}>
                    <div className="h-4 w-40 rounded" style={{ backgroundColor: 'rgba(0,0,0,.08)' }}></div>
                    <div className="h-3 w-24 rounded mt-2" style={{ backgroundColor: 'rgba(0,0,0,.05)' }}></div>
                </div>
            </div>
            
            {/* KPI cards row */}
            <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3">
                {[1, 2, 3, 4].map(i => (
                    <div key={i} className="rounded-xl p-4 shadow-sm border animate-pulse" style={{ backgroundColor: 'rgb(var(--surface-1))', borderColor: 'rgba(0,0,0,.08)', height: '80px' }}>
                        <div className="h-3 w-24 rounded" style={{ backgroundColor: 'rgba(0,0,0,.08)' }}></div>
                        <div className="h-6 w-16 rounded mt-2" style={{ backgroundColor: 'rgba(0,0,0,.08)' }}></div>
                    </div>
                ))}
            </div>
            
            {/* Bottom row */}
            <div className="grid grid-cols-1 lg:grid-cols-3 gap-4">
                {[1, 2, 3].map(i => (
                    <div key={i} className="rounded-xl p-4 shadow-sm border animate-pulse" style={{ backgroundColor: 'rgb(var(--surface-1))', borderColor: 'rgba(0,0,0,.08)', height: '280px' }}>
                        <div className="h-4 w-32 rounded" style={{ backgroundColor: 'rgba(0,0,0,.08)' }}></div>
                        <div className="h-3 w-24 rounded mt-2" style={{ backgroundColor: 'rgba(0,0,0,.05)' }}></div>
                    </div>
                ))}
            </div>
        </div>
    );
}