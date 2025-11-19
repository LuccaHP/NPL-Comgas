'use client';

import { Message as ChatMessage } from '@/types/chat';
import { User, Bot, AlertCircle, Clock } from 'lucide-react';
import clsx from 'clsx';
import AudioResultDownload from './AudioResultDownload';
import QAReportPDF from './QAReportPDF';
import RAGReport from './RAGReport';

interface MessageProps { message: ChatMessage; }

export default function Message({ message }: MessageProps) {
    const isUser = message.sender === 'user';
    const isError = message.status === 'error';
    const isSending = message.status === 'sending';

    // Debug log para verificar se audioProcessingResult está presente
    if (message.audioProcessingResult) {
        console.log('Message com audioProcessingResult:', message);
    }

    return (
        <div className={clsx('flex gap-3 px-4 py-2 animate-slide-up', isUser ? 'justify-end' : 'justify-start')}>
            {!isUser && (
                <div className="flex-shrink-0 w-8 h-8 rounded-full flex items-center justify-center" style={{ backgroundColor: 'rgb(var(--brand-primary))' }}>
                    <Bot className="w-5 h-5 text-white" />
                </div>
            )}

            <div
                className={clsx(
                    'max-w-xs sm:max-w-sm md:max-w-md lg:max-w-lg xl:max-w-xl rounded-2xl px-4 py-3 shadow-sm',
                    isUser ? 'text-white' : '',
                    isError && 'text-white',
                    isSending && 'opacity-85'
                )}
                style={{
                    backgroundColor: isError
                        ? '#b91c1c'
                        : isUser
                            ? 'rgb(var(--brand-primary))'
                            : 'rgb(var(--surface-2))',
                    color: isUser || isError ? undefined : 'rgb(var(--color-text))'
                }}
            >
                {message.file && (
                    <div className="flex items-center gap-2 p-2 rounded-lg mb-2 border"
                        style={{
                            backgroundColor: isUser ? 'rgba(255,255,255,.1)' : 'rgb(var(--surface-1))',
                            borderColor: 'rgba(0,0,0,.08)'
                        }}
                    >
                        <div className="text-sm">
                            📎 {message.file.name}
                            <div className="text-xs/relaxed opacity-80">{(message.file.size / 1024).toFixed(1)} KB</div>
                        </div>
                    </div>
                )}

                <div className="whitespace-pre-wrap break-words leading-relaxed">{message.text}</div>

                {/* Resultado da análise de QA */}
                {message.qaAnalysisResult && (
                    <QAReportPDF 
                        result={message.qaAnalysisResult} 
                        fileName={message.file?.name || 'audio_file'}
                    />
                )}

                {/* Relatório RAG - detectar se a mensagem contém relatório */}
                {message.reportContent && (
                    <RAGReport 
                        report={message.reportContent}
                        className="mt-3"
                    />
                )}

                <div className={clsx('flex items-center gap-1 mt-1 text-[11px]', isUser ? 'text-white/80' : '')} style={{ color: isUser ? undefined : 'rgb(var(--color-muted))' }}>
                    {isSending && <Clock className="w-3 h-3" />}
                    {isError && <AlertCircle className="w-3 h-3" />}
                    <span>
                        {new Date(message.timestamp).toLocaleTimeString('pt-BR', { hour: '2-digit', minute: '2-digit' })}
                    </span>
                </div>
            </div>

            {isUser && (
                <div className="flex-shrink-0 w-8 h-8 rounded-full flex items-center justify-center" style={{ backgroundColor: 'rgb(var(--surface-2))' }}>
                    <User className="w-5 h-5" style={{ color: 'rgb(var(--color-text))' }} />
                </div>
            )}
        </div>
    );
} 