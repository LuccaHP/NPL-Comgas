'use client';

import { useRef } from 'react';
import Image from 'next/image';
import { Message as ChatMessageType } from '@/types/chat';
import Message from './Message';

interface MessageListProps {
    messages: ChatMessageType[];
    isLoading: boolean;
}

export default function MessageList({ messages, isLoading }: MessageListProps) {
    const containerRef = useRef<HTMLDivElement>(null);

    return (
        <div ref={containerRef} className="flex-1 h-full min-h-0 w-full overflow-y-auto scrollbar-thin overscroll-contain" style={{ backgroundColor: 'transparent' }}>
            <div className="flex flex-col">
                {messages.length === 0 ? (
                    <div className="flex-1 flex items-center justify-center p-8">
                        <div className="text-center" style={{ color: 'rgb(var(--color-muted))' }}>
                            <div className="w-16 h-16 mx-auto mb-4 rounded-full grid place-items-center overflow-hidden" style={{ backgroundColor: 'rgb(var(--surface-2))' }}>
                                <Image
                                    src="/images/congas.png"
                                    alt="Congas Logo"
                                    width={48}
                                    height={48}
                                    className="object-contain scale-75"
                                />
                            </div>
                            <h3 className="text-lg font-medium mb-2" style={{ color: 'rgb(var(--color-text))' }}>Bem-vindo ao ChatBot!</h3>
                            <p className="text-sm max-w-sm mx-auto">Envie uma mensagem para começar a conversa. Você também pode anexar arquivos.</p>
                        </div>
                    </div>
                ) : (
                    <div className="pb-24">
                        {messages.map((message) => (
                            <Message key={message.id} message={message} />
                        ))}

                        {isLoading && (
                            <div className="flex gap-3 p-4">
                                    <div className="flex-shrink-0 w-8 h-8 rounded-full flex items-center justify-center overflow-hidden" style={{ backgroundColor: 'rgb(var(--brand-primary))' }}>
                                        <Image
                                            src="/images/congas.png"
                                            alt="Congas Logo"
                                            width={18}
                                            height={18}
                                            className="object-contain scale-75"
                                        />
                                    </div>
                                <div className="rounded-2xl px-4 py-3 shadow-sm" style={{ backgroundColor: 'rgb(var(--surface-2))' }}>
                                    <div className="flex gap-1">
                                        <div className="w-2 h-2 rounded-full animate-bounce" style={{ backgroundColor: 'rgb(var(--color-muted))' }}></div>
                                        <div className="w-2 h-2 rounded-full animate-bounce delay-100" style={{ backgroundColor: 'rgb(var(--color-muted))' }}></div>
                                        <div className="w-2 h-2 rounded-full animate-bounce delay-200" style={{ backgroundColor: 'rgb(var(--color-muted))' }}></div>
                                    </div>
                                </div>
                            </div>
                        )}
                    </div>
                )}
                {/* Auto-scroll disabled intentionally */}
            </div>
        </div>
    );
}

// TODO: virtualização para conversas longas 