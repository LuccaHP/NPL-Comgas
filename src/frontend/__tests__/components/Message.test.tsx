import { render, screen } from '@testing-library/react'
import Message from '../../components/Message'
import { Message as ChatMessage } from '../../types/chat'

// Mock dos componentes filhos para evitar problemas
jest.mock('../../components/AudioResultDownload', () =>
    ({ result, fileName }: any) => <div data-testid="audio-result-download">Audio Result Download for {fileName}</div>
)

jest.mock('../../components/QAReportPDF', () =>
    ({ result, fileName }: any) => <div data-testid="qa-report-pdf">QA Report PDF for {fileName}</div>
)

// Mock Lucide icons
jest.mock('lucide-react', () => ({
    User: () => <div data-testid="user-icon">User</div>,
    Bot: () => <div data-testid="bot-icon">Bot</div>,
    AlertCircle: () => <div data-testid="alert-icon">Alert</div>,
    Clock: () => <div data-testid="clock-icon">Clock</div>,
}))

// Mock CSS custom properties
Object.defineProperty(window, 'getComputedStyle', {
    value: () => ({
        getPropertyValue: (prop: string) => {
            if (prop === '--brand-primary') return '0, 124, 186';
            if (prop === '--surface-1') return '255, 255, 255';
            if (prop === '--surface-2') return '248, 250, 252';
            if (prop === '--color-text') return '15, 23, 42';
            if (prop === '--color-muted') return '100, 116, 139';
            return '';
        },
    }),
})

describe('Message Component (Real)', () => {
    const mockUserMessage: ChatMessage = {
        id: 'msg_1',
        text: 'Hello, this is a user message',
        sender: 'user',
        timestamp: new Date('2024-01-01T10:00:00Z'),
        status: 'sent',
    }

    const mockBotMessage: ChatMessage = {
        id: 'msg_2',
        text: 'Hello, this is a bot response',
        sender: 'bot',
        timestamp: new Date('2024-01-01T10:01:00Z'),
        status: 'sent',
    }

    it('renders user message correctly', () => {
        render(<Message message={mockUserMessage} />)

        expect(screen.getByText('Hello, this is a user message')).toBeInTheDocument()
        expect(screen.getByText('07:00')).toBeInTheDocument() // Adjusted for timezone
        expect(screen.getByTestId('user-icon')).toBeInTheDocument()

        const messageContainer = screen.getByText('Hello, this is a user message').closest('.flex')
        expect(messageContainer).toHaveClass('justify-end')
    })

    it('renders bot message correctly', () => {
        render(<Message message={mockBotMessage} />)

        expect(screen.getByText('Hello, this is a bot response')).toBeInTheDocument()
        expect(screen.getByText('07:01')).toBeInTheDocument() // Adjusted for timezone
        expect(screen.getByTestId('bot-icon')).toBeInTheDocument()

        const messageContainer = screen.getByText('Hello, this is a bot response').closest('.flex')
        expect(messageContainer).toHaveClass('justify-start')
    })

    it('renders message with file attachment', () => {
        const messageWithFile: ChatMessage = {
            ...mockUserMessage,
            file: { name: 'document.pdf', size: 1024, type: 'application/pdf' }
        }

        render(<Message message={messageWithFile} />)

        expect(screen.getByText('📎 document.pdf')).toBeInTheDocument()
        expect(screen.getByText('1.0 KB')).toBeInTheDocument()
    })

    it('renders sending message with clock icon', () => {
        const sendingMessage: ChatMessage = {
            ...mockUserMessage,
            status: 'sending'
        }

        render(<Message message={sendingMessage} />)

        expect(screen.getByTestId('clock-icon')).toBeInTheDocument()

        const messageContainer = screen.getByText('Hello, this is a user message').closest('.rounded-2xl')
        expect(messageContainer).toHaveClass('opacity-85')
    })

    it('renders error message with alert icon', () => {
        const errorMessage: ChatMessage = {
            ...mockUserMessage,
            status: 'error'
        }

        render(<Message message={errorMessage} />)

        expect(screen.getByTestId('alert-icon')).toBeInTheDocument()
    })

    it('renders message with QA analysis result', () => {
        const messageWithQA: ChatMessage = {
            ...mockBotMessage,
            qaAnalysisResult: {
                id: 'qa-1',
                id_cliente: 'CLIENT-001',
                id_atendente: 'AGENT-001',
                date: new Date(),
                atendidos: 5,
                nao_atendidos: 2,
                nao_aplicaveis: 1,
                resultados: []
            },
            file: { name: 'audio.mp3', size: 2048, type: 'audio/mpeg' }
        }

        render(<Message message={messageWithQA} />)

        expect(screen.getByTestId('qa-report-pdf')).toBeInTheDocument()
        expect(screen.getByText('QA Report PDF for audio.mp3')).toBeInTheDocument()
    })

    it('formats file size correctly', () => {
        const messageWithLargeFile: ChatMessage = {
            ...mockUserMessage,
            file: { name: 'large-file.pdf', size: 2560, type: 'application/pdf' }
        }

        render(<Message message={messageWithLargeFile} />)

        expect(screen.getByText('2.5 KB')).toBeInTheDocument()
    })

    it('displays timestamp in correct format', () => {
        const messageAtSpecificTime: ChatMessage = {
            ...mockUserMessage,
            timestamp: new Date('2024-01-01T14:30:00Z')
        }

        render(<Message message={messageAtSpecificTime} />)

        expect(screen.getByText('11:30')).toBeInTheDocument() // Adjusted for timezone
    })

    it('applies correct styling for user message', () => {
        render(<Message message={mockUserMessage} />)

        const messageContainer = screen.getByText('Hello, this is a user message').closest('.rounded-2xl')
        expect(messageContainer).toBeInTheDocument()
        expect(messageContainer).toHaveClass('text-white')
    })

    it('applies correct styling for bot message', () => {
        render(<Message message={mockBotMessage} />)

        const messageContainer = screen.getByText('Hello, this is a bot response').closest('.rounded-2xl')
        expect(messageContainer).toBeInTheDocument()
        expect(messageContainer).not.toHaveClass('text-white')
    })

    it('handles multiline text correctly', () => {
        const multilineMessage: ChatMessage = {
            ...mockUserMessage,
            text: 'Line 1\nLine 2\nLine 3'
        }

        render(<Message message={multilineMessage} />)

        // Since whitespace-pre-wrap preserves line breaks, we need to check for each line
        expect(screen.getByText(/Line 1/)).toBeInTheDocument()
        expect(screen.getByText(/Line 2/)).toBeInTheDocument()
        expect(screen.getByText(/Line 3/)).toBeInTheDocument()
    })

    it('handles long text with word breaking', () => {
        const longTextMessage: ChatMessage = {
            ...mockUserMessage,
            text: 'This is a very long message that should break words properly when it exceeds the maximum width of the container'
        }

        render(<Message message={longTextMessage} />)

        const textElement = screen.getByText(/This is a very long message/)
        expect(textElement).toHaveClass('break-words')
    })

    it('logs debug info for audio processing result', () => {
        const consoleSpy = jest.spyOn(console, 'log').mockImplementation()

        const messageWithAudio: ChatMessage = {
            ...mockBotMessage,
            audioProcessingResult: {
                id: 'audio-1',
                transcript: 'Test transcript',
                confidence: 0.95,
                processingTime: 1500
            }
        }

        render(<Message message={messageWithAudio} />)

        expect(consoleSpy).toHaveBeenCalledWith('Message com audioProcessingResult:', messageWithAudio)

        consoleSpy.mockRestore()
    })

    it('renders without QA analysis when not present', () => {
        render(<Message message={mockUserMessage} />)

        expect(screen.queryByTestId('qa-report-pdf')).not.toBeInTheDocument()
    })

    it('renders without file attachment when not present', () => {
        render(<Message message={mockUserMessage} />)

        expect(screen.queryByText(/📎/)).not.toBeInTheDocument()
    })
})