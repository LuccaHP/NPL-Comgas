import {
    ALLOWED_FILE_TYPES,
    MAX_FILE_SIZE,
    Message,
    FileAttachment,
    AudioProcessingResult,
    QAAnalysisResult,
    ChatState,
    SendMessageRequest,
    SendMessageResponse
} from '@/types/chat'

describe('Chat Types', () => {
    describe('Constants', () => {
        it('ALLOWED_FILE_TYPES contains expected file types', () => {
            expect(ALLOWED_FILE_TYPES).toContain('image/jpeg')
            expect(ALLOWED_FILE_TYPES).toContain('image/png')
            expect(ALLOWED_FILE_TYPES).toContain('image/gif')
            expect(ALLOWED_FILE_TYPES).toContain('application/pdf')
            expect(ALLOWED_FILE_TYPES).toContain('text/plain')
            expect(ALLOWED_FILE_TYPES).toContain('audio/mpeg')
            expect(ALLOWED_FILE_TYPES).toContain('audio/wav')
            expect(ALLOWED_FILE_TYPES).toContain('audio/ogg')
        })

        it('MAX_FILE_SIZE is 10MB', () => {
            expect(MAX_FILE_SIZE).toBe(10 * 1024 * 1024)
        })
    })

    describe('Message Interface', () => {
        it('accepts valid message with required fields', () => {
            const message: Message = {
                id: 'test-id',
                text: 'Test message',
                sender: 'user',
                timestamp: new Date(),
                status: 'sent'
            }

            expect(message.id).toBe('test-id')
            expect(message.text).toBe('Test message')
            expect(message.sender).toBe('user')
            expect(message.status).toBe('sent')
        })

        it('accepts message with string timestamp', () => {
            const message: Message = {
                id: 'test-id',
                text: 'Test message',
                sender: 'bot',
                timestamp: '2023-10-01T10:00:00Z',
                status: 'sent'
            }

            expect(typeof message.timestamp).toBe('string')
        })

        it('accepts message with optional fields', () => {
            const fileAttachment: FileAttachment = {
                name: 'test.pdf',
                size: 1024,
                type: 'application/pdf',
                url: 'http://example.com/test.pdf'
            }

            const message: Message = {
                id: 'test-id',
                text: 'Test message',
                sender: 'user',
                timestamp: new Date(),
                status: 'sent',
                file: fileAttachment,
                audioProcessingResult: {
                    call_id: 'call-123',
                    transcript_id: 'transcript-123',
                    analysis_score: 85.5,
                    formatted_transcript: {
                        id: 'formatted-123',
                        id_cliente: 'client-123',
                        id_atendente: 'agent-123',
                        date: '2023-10-01',
                        transcript: [],
                        full_text: 'Test transcript'
                    }
                }
            }

            expect(message.file).toBeDefined()
            expect(message.audioProcessingResult).toBeDefined()
        })
    })

    describe('FileAttachment Interface', () => {
        it('accepts valid file attachment', () => {
            const file: FileAttachment = {
                name: 'document.pdf',
                size: 2048,
                type: 'application/pdf'
            }

            expect(file.name).toBe('document.pdf')
            expect(file.size).toBe(2048)
            expect(file.type).toBe('application/pdf')
        })

        it('accepts file attachment with optional URL', () => {
            const file: FileAttachment = {
                name: 'image.jpg',
                size: 1024,
                type: 'image/jpeg',
                url: 'https://example.com/image.jpg'
            }

            expect(file.url).toBe('https://example.com/image.jpg')
        })
    })

    describe('AudioProcessingResult Interface', () => {
        it('accepts valid audio processing result', () => {
            const result: AudioProcessingResult = {
                call_id: 'call-456',
                transcript_id: 'transcript-456',
                analysis_score: 92.3,
                formatted_transcript: {
                    id: 'formatted-456',
                    id_cliente: 'client-456',
                    id_atendente: 'agent-456',
                    date: '2023-10-01',
                    transcript: [
                        {
                            segment: 'Hello, how can I help you?',
                            atendente: true,
                            start_time: 0,
                            end_time: 3.5,
                            delta_pitch: 0.2
                        },
                        {
                            segment: 'I need help with my account',
                            atendente: false,
                            start_time: 4.0,
                            end_time: 7.2,
                            delta_pitch: -0.1
                        }
                    ],
                    full_text: 'Complete conversation transcript'
                }
            }

            expect(result.call_id).toBe('call-456')
            expect(result.analysis_score).toBe(92.3)
            expect(result.formatted_transcript.transcript).toHaveLength(2)
        })
    })

    describe('QAAnalysisResult Interface', () => {
        it('accepts valid QA analysis result', () => {
            const result: QAAnalysisResult = {
                id: 'qa-789',
                id_cliente: 'client-789',
                id_atendente: 'agent-789',
                date: '2023-10-01',
                resultados: [
                    {
                        criterio_id: 'criteria-1',
                        descricao: 'Saudação adequada',
                        status: 'Atendido',
                        justificativa: 'Atendente cumprimentou o cliente adequadamente'
                    },
                    {
                        criterio_id: 'criteria-2',
                        descricao: 'Resolução do problema',
                        status: 'Não Atendido',
                        justificativa: 'Problema não foi completamente resolvido'
                    }
                ],
                atendidos: 1,
                nao_atendidos: 1,
                nao_aplicaveis: 0
            }

            expect(result.resultados).toHaveLength(2)
            expect(result.atendidos).toBe(1)
            expect(result.nao_atendidos).toBe(1)
            expect(result.nao_aplicaveis).toBe(0)
        })
    })

    describe('ChatState Interface', () => {
        it('accepts valid chat state', () => {
            const state: ChatState = {
                messages: [],
                isLoading: false,
                error: null
            }

            expect(state.messages).toEqual([])
            expect(state.isLoading).toBe(false)
            expect(state.error).toBeNull()
        })

        it('accepts chat state with messages and error', () => {
            const state: ChatState = {
                messages: [
                    {
                        id: 'msg-1',
                        text: 'Test',
                        sender: 'user',
                        timestamp: new Date(),
                        status: 'sent'
                    }
                ],
                isLoading: true,
                error: 'Network error'
            }

            expect(state.messages).toHaveLength(1)
            expect(state.isLoading).toBe(true)
            expect(state.error).toBe('Network error')
        })
    })

    describe('SendMessageRequest Interface', () => {
        it('accepts request with text only', () => {
            const request: SendMessageRequest = {
                text: 'Hello world'
            }

            expect(request.text).toBe('Hello world')
            expect(request.file).toBeUndefined()
        })

        it('accepts request with text and file', () => {
            const file = new File(['content'], 'test.txt', { type: 'text/plain' })
            const request: SendMessageRequest = {
                text: 'File attached',
                file: file
            }

            expect(request.text).toBe('File attached')
            expect(request.file).toBe(file)
        })
    })

    describe('SendMessageResponse Interface', () => {
        it('accepts successful response', () => {
            const response: SendMessageResponse = {
                success: true,
                message: {
                    id: 'response-1',
                    text: 'Response text',
                    sender: 'bot',
                    timestamp: new Date(),
                    status: 'sent'
                }
            }

            expect(response.success).toBe(true)
            expect(response.message).toBeDefined()
            expect(response.error).toBeUndefined()
        })

        it('accepts error response', () => {
            const response: SendMessageResponse = {
                success: false,
                error: 'Something went wrong'
            }

            expect(response.success).toBe(false)
            expect(response.error).toBe('Something went wrong')
            expect(response.message).toBeUndefined()
        })
    })

    describe('Type Validation', () => {
        it('validates message sender types', () => {
            const userMessage: Message = {
                id: '1',
                text: 'User message',
                sender: 'user',
                timestamp: new Date(),
                status: 'sent'
            }

            const botMessage: Message = {
                id: '2',
                text: 'Bot message',
                sender: 'bot',
                timestamp: new Date(),
                status: 'sent'
            }

            expect(userMessage.sender).toBe('user')
            expect(botMessage.sender).toBe('bot')
        })

        it('validates message status types', () => {
            const sendingMessage: Message = {
                id: '1',
                text: 'Sending',
                sender: 'user',
                timestamp: new Date(),
                status: 'sending'
            }

            const sentMessage: Message = {
                id: '2',
                text: 'Sent',
                sender: 'user',
                timestamp: new Date(),
                status: 'sent'
            }

            const errorMessage: Message = {
                id: '3',
                text: 'Error',
                sender: 'user',
                timestamp: new Date(),
                status: 'error'
            }

            expect(sendingMessage.status).toBe('sending')
            expect(sentMessage.status).toBe('sent')
            expect(errorMessage.status).toBe('error')
        })

        it('validates QA status types', () => {
            const qaResult: QAAnalysisResult = {
                id: 'qa-1',
                id_cliente: 'client-1',
                id_atendente: 'agent-1',
                date: '2023-10-01',
                resultados: [
                    {
                        criterio_id: 'c1',
                        descricao: 'Test criteria',
                        status: 'Atendido',
                        justificativa: 'Met criteria'
                    },
                    {
                        criterio_id: 'c2',
                        descricao: 'Test criteria 2',
                        status: 'Não Atendido',
                        justificativa: 'Did not meet criteria'
                    },
                    {
                        criterio_id: 'c3',
                        descricao: 'Test criteria 3',
                        status: 'Não Aplicável',
                        justificativa: 'Not applicable'
                    }
                ],
                atendidos: 1,
                nao_atendidos: 1,
                nao_aplicaveis: 1
            }

            expect(qaResult.resultados[0].status).toBe('Atendido')
            expect(qaResult.resultados[1].status).toBe('Não Atendido')
            expect(qaResult.resultados[2].status).toBe('Não Aplicável')
        })
    })
})
