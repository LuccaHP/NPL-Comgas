'use client';

import { useState, useCallback } from 'react';
import { Message as ChatMessage, ChatState } from '@/types/chat';
import MessageList from './MessageList';
import ChatInput from './ChatInput';

export default function Chat() {
    const [chatState, setChatState] = useState<ChatState>({
        messages: [],
        isLoading: false,
        error: null
    });

    const generateMessageId = useCallback(() => {
        return `msg_${Date.now()}_${Math.random().toString(36).substr(2, 9)}`;
    }, []);

    const handleSendMessage = useCallback(async (text: string, file?: File) => {
        setChatState((prev: ChatState) => ({ ...prev, error: null }));

        const userMessage: ChatMessage = {
            id: generateMessageId(),
            text,
            sender: 'user',
            timestamp: new Date(),
            status: 'sending',
            file: file ? { name: file.name, size: file.size, type: file.type } : undefined,
        };

        setChatState((prev: ChatState) => ({
            ...prev,
            messages: [...prev.messages, userMessage],
        }));

        try {
            setChatState((prev: ChatState) => ({
                ...prev,
                isLoading: true,
                messages: prev.messages.map((msg: ChatMessage) => (msg.id === userMessage.id ? { ...msg, status: 'sent' } : msg)),
            }));

            const formData = new FormData();
            formData.append('text', text);
            if (file) formData.append('file', file);

            const response = await fetch('/api/chat/send', { method: 'POST', body: formData });
            const result = await response.json();
            if (!result.success) throw new Error(result.error || 'Erro ao enviar mensagem');

            if (result.message) {
                setChatState((prev: ChatState) => ({ ...prev, messages: [...prev.messages, result.message], isLoading: false }));
            }
        } catch (error) {
            const errorMessage = error instanceof Error ? error.message : 'Erro desconhecido';
            setChatState((prev: ChatState) => ({
                ...prev,
                isLoading: false,
                error: errorMessage,
                messages: prev.messages.map((msg: ChatMessage) => (msg.id === userMessage.id ? { ...msg, status: 'error' } : msg)),
            }));

            setTimeout(() => {
                const errorSystemMessage: ChatMessage = {
                    id: generateMessageId(),
                    text: `Desculpe, ocorreu um erro: ${errorMessage}. Tente novamente.`,
                    sender: 'bot',
                    timestamp: new Date(),
                    status: 'sent',
                };
                setChatState((prev: ChatState) => ({ ...prev, messages: [...prev.messages, errorSystemMessage] }));
            }, 500);
        }
    }, [generateMessageId]);

    return (
        <div className="flex flex-col h-full min-h-0" style={{ backgroundColor: 'transparent' }}>
            {/* Header local (opcional) removido para usar o do AppShell */}

            {/* Área de mensagens (única área rolável) */}
            <div className="flex-1 min-h-0">
                <MessageList messages={chatState.messages} isLoading={chatState.isLoading} />
            </div>

            {/* Erro global */}
            {chatState.error && (
                <div className="mx-4 mb-2 p-3 bg-red-900/30 border border-red-700/40 rounded-lg">
                    <div className="flex items-center gap-2">
                        <span className="text-red-400">⚠️</span>
                        <p className="text-red-200 text-sm">{chatState.error}</p>
                        <button onClick={() => setChatState((prev: ChatState) => ({ ...prev, error: null }))} className="ml-auto text-red-300 hover:text-red-200">✕</button>
                    </div>
                </div>
            )}

            {/* Input com gradiente sutil para transição com o conteúdo */}
            <div
                className="flex justify-center w-full px-4 py-3 safe-bottom"
                style={{
                    background: 'linear-gradient(to top, rgb(var(--surface-1)) 55%, rgba(var(--surface-1), 0.5) 82%, rgba(var(--surface-1), 0) 100%)'
                }}
            >
                <div className="w-full max-w-5xl">
                    <ChatInput onSendMessage={handleSendMessage} disabled={false} />
                </div>
            </div>
        </div>
    );
}

// TODO: Melhorias futuras a considerar:
// 1. Implementar persistência de mensagens (localStorage ou banco de dados)
// 2. Adicionar histórico de conversas
// 3. Implementar notificações push para novas mensagens
// 4. Adicionar suporte a markdown nas mensagens
// 5. Implementar sistema de typing indicators mais sofisticado
// 6. Adicionar suporte a mensagens de voz
// 7. Implementar busca no histórico de mensagens 