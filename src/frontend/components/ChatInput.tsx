'use client';

import { useState, useRef, KeyboardEvent } from 'react';
import { Send, Paperclip, X } from 'lucide-react';
import { ALLOWED_FILE_TYPES, MAX_FILE_SIZE } from '@/types/chat';
import clsx from 'clsx';

interface ChatInputProps { onSendMessage: (text: string, file?: File) => void; disabled?: boolean; }

export default function ChatInput({ onSendMessage, disabled }: ChatInputProps) {
    const [message, setMessage] = useState('');
    const [attachedFile, setAttachedFile] = useState<File | null>(null);
    const [fileError, setFileError] = useState<string | null>(null);
    const fileInputRef = useRef<HTMLInputElement>(null);
    const textareaRef = useRef<HTMLTextAreaElement>(null);

    const validateFile = (file: File): string | null => {
        if (file.size > MAX_FILE_SIZE) return `Arquivo muito grande. Tamanho máximo: ${MAX_FILE_SIZE / 1024 / 1024}MB`;
        if (!ALLOWED_FILE_TYPES.includes(file.type as any)) return 'Tipo de arquivo não permitido. Formatos aceitos: JPEG, PNG, GIF, PDF, TXT, DOC, DOCX, MP3, WAV, AAC, OGG';
        return null;
    };

    const handleFileSelect = (event: React.ChangeEvent<HTMLInputElement>) => {
        const file = event.target.files?.[0];
        setFileError(null);
        if (file) {
            const error = validateFile(file);
            if (error) { setFileError(error); return; }
            setAttachedFile(file);
        }
        if (fileInputRef.current) fileInputRef.current.value = '';
    };

    const removeAttachedFile = () => { setAttachedFile(null); setFileError(null); };

    const handleSend = () => {
        const trimmedMessage = message.trim();
        if (!trimmedMessage && !attachedFile) return;
        const textToSend = trimmedMessage || (attachedFile ? `📎 ${attachedFile.name}` : '');
        onSendMessage(textToSend, attachedFile || undefined);
        setMessage(''); setAttachedFile(null); setFileError(null);
        // Mantém o foco e não desabilita o input durante envio
        requestAnimationFrame(() => textareaRef.current?.focus());
    };

    const handleKeyPress = (e: KeyboardEvent<HTMLTextAreaElement>) => { if (e.key === 'Enter' && !e.shiftKey) { e.preventDefault(); handleSend(); } };

    const handleTextareaChange = (e: React.ChangeEvent<HTMLTextAreaElement>) => {
        const value = e.target.value; setMessage(value);
        const textarea = e.target; textarea.style.height = 'auto'; textarea.style.height = `${Math.min(textarea.scrollHeight, 120)}px`;
    };

    return (
        <div className="py-2">
            {attachedFile && (
                <div className="mb-3 p-2 border rounded-lg flex items-center justify-between" style={{ backgroundColor: 'rgb(var(--surface-2))', borderColor: 'rgba(0,0,0,.08)' }}>
                    <div className="flex items-center gap-2 text-sm" style={{ color: 'rgb(var(--color-text))' }}>
                        <Paperclip className="w-4 h-4" style={{ color: 'rgb(var(--brand-primary))' }} />
                        <span>{attachedFile.name}</span>
                        <span className="text-xs" style={{ color: 'rgb(var(--color-muted))' }}>({(attachedFile.size / 1024).toFixed(1)} KB)</span>
                    </div>
                    <button onClick={removeAttachedFile} className="p-1" style={{ color: 'rgb(148 163 184)' }} type="button">
                        <X className="w-4 h-4" />
                    </button>
                </div>
            )}

            {fileError && (
                <div className="mb-3 p-2 rounded-lg" style={{ background: 'rgba(185,28,28,.12)', border: '1px solid rgba(185,28,28,.35)' }}>
                    <p className="text-sm" style={{ color: '#fecaca' }}>{fileError}</p>
                </div>
            )}

            {/* Container único arredondado */}
            <div
                className="flex items-center gap-2 rounded-2xl shadow-sm"
                style={{
                    background: 'rgb(var(--surface-1))',
                    border: '1px solid rgba(0,0,0,.06)',
                    padding: '10px'
                }}
            >
                {/* Botão de anexo */}
                <button
                    onClick={() => fileInputRef.current?.click()}
                    disabled={disabled}
                    className={clsx('flex-shrink-0 grid place-items-center rounded-xl', disabled ? 'cursor-not-allowed opacity-60' : '')}
                    style={{ width: 44, height: 44, backgroundColor: 'rgba(0,0,0,.04)', color: 'rgb(var(--color-text))' }}
                    type="button"
                    title="Anexar arquivo"
                >
                    <Paperclip className="w-5 h-5" />
                </button>

                <input ref={fileInputRef} type="file" onChange={handleFileSelect} accept={ALLOWED_FILE_TYPES.join(',')} className="hidden" />

                {/* Textarea sem borda, ocupa o espaço */}
                <div className="flex-1">
                    <textarea
                        ref={textareaRef}
                        value={message}
                        onChange={handleTextareaChange}
                        onKeyPress={handleKeyPress}
                        placeholder="Digite sua mensagem... (Enter para enviar, Shift+Enter para quebra de linha)"
                        disabled={disabled}
                        className={clsx('w-full resize-none px-3 py-2 rounded-lg', disabled && 'opacity-60 cursor-not-allowed')}
                        style={{
                            background: 'transparent',
                            color: 'rgb(var(--color-text))',
                            border: 'none',
                            outline: 'none',
                            minHeight: '44px',
                            maxHeight: '120px',
                            lineHeight: '1.4'
                        }}
                    />
                </div>

                {/* Botão de envio */}
                <button
                    onClick={handleSend}
                    disabled={disabled || (!message.trim() && !attachedFile)}
                    className={clsx('flex-shrink-0 grid place-items-center rounded-xl text-white', disabled || (!message.trim() && !attachedFile) ? 'opacity-60 cursor-not-allowed' : '')}
                    style={{ width: 44, height: 44, backgroundColor: 'rgb(var(--brand-primary))', boxShadow: '0 1px 2px rgba(0,0,0,.06)' }}
                    type="button"
                    title="Enviar mensagem"
                >
                    <Send className="w-5 h-5" />
                </button>
            </div>

            <div className="mt-2 text-xs" style={{ color: 'rgb(var(--color-muted))' }}>Formatos aceitos: JPEG, PNG, GIF, PDF, TXT, DOC, DOCX, MP3, WAV, AAC, OGG (máx. 10MB)</div>
        </div>
    );
} 