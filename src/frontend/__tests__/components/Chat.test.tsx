import { render, screen, fireEvent, waitFor } from '@testing-library/react'
import userEvent from '@testing-library/user-event'
import Chat from '../../components/Chat'

// Mock fetch
const mockFetch = jest.fn()
global.fetch = mockFetch

// Mock Next.js Image component
jest.mock('next/image', () => {
    return function MockImage({ src, alt, ...props }: any) {
        return <img src={src} alt={alt} {...props} />
    }
})

// Mock Next.js navigation
jest.mock('next/navigation', () => ({
    useRouter: () => ({
        push: jest.fn(),
        replace: jest.fn(),
        back: jest.fn(),
        prefetch: jest.fn(),
    }),
    useSearchParams: () => new URLSearchParams(),
    usePathname: () => '/',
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

describe('Chat Component (Real)', () => {
    beforeEach(() => {
        mockFetch.mockClear()
        jest.clearAllMocks()
    })

    it('renders initial empty state', () => {
        render(<Chat />)

        expect(screen.getByText('Bem-vindo ao ChatBot!')).toBeInTheDocument()
        expect(screen.getByText('Envie uma mensagem para começar a conversa. Você também pode anexar arquivos.')).toBeInTheDocument()
    })

    it('renders chat interface correctly', () => {
        render(<Chat />)

        // Should have the main chat container
        const chatContainer = screen.getByText('Bem-vindo ao ChatBot!').closest('.flex.flex-col.h-full')
        expect(chatContainer).toBeInTheDocument()

        // Should have input field
        expect(screen.getByPlaceholderText('Digite sua mensagem... (Enter para enviar, Shift+Enter para quebra de linha)')).toBeInTheDocument()

        // Should have send button
        expect(screen.getByTitle('Enviar mensagem')).toBeInTheDocument()
    })

    it('adds user message when sending', async () => {
        mockFetch.mockResolvedValueOnce({
            json: () => Promise.resolve({
                success: true,
                message: {
                    id: 'bot-1',
                    text: 'Bot response',
                    sender: 'bot',
                    timestamp: new Date(),
                    status: 'sent'
                }
            })
        })

        render(<Chat />)

        const input = screen.getByPlaceholderText('Digite sua mensagem... (Enter para enviar, Shift+Enter para quebra de linha)')
        const sendButton = screen.getByTitle('Enviar mensagem')

        fireEvent.change(input, { target: { value: 'Test message' } })
        fireEvent.click(sendButton)

        // Should show user message
        await waitFor(() => {
            expect(screen.getByText('Test message')).toBeInTheDocument()
        })
    })

    it('shows loading state while processing', async () => {
        // Mock a delayed response
        mockFetch.mockImplementationOnce(() =>
            new Promise(resolve =>
                setTimeout(() => resolve({
                    json: () => Promise.resolve({
                        success: true,
                        message: {
                            id: 'bot-1',
                            text: 'Bot response',
                            sender: 'bot',
                            timestamp: new Date(),
                            status: 'sent'
                        }
                    })
                }), 100)
            )
        )

        render(<Chat />)

        const input = screen.getByPlaceholderText('Digite sua mensagem... (Enter para enviar, Shift+Enter para quebra de linha)')
        const sendButton = screen.getByTitle('Enviar mensagem')

        fireEvent.change(input, { target: { value: 'Test message' } })
        fireEvent.click(sendButton)

        // Should show loading dots
        await waitFor(() => {
            const loadingDots = screen.getAllByText('', { selector: '.animate-bounce' })
            expect(loadingDots.length).toBe(3)
        })
    })

    it('handles successful message sending', async () => {
        mockFetch.mockResolvedValueOnce({
            json: () => Promise.resolve({
                success: true,
                message: {
                    id: 'bot-1',
                    text: 'Bot response',
                    sender: 'bot',
                    timestamp: new Date(),
                    status: 'sent'
                }
            })
        })

        render(<Chat />)

        const input = screen.getByPlaceholderText('Digite sua mensagem... (Enter para enviar, Shift+Enter para quebra de linha)')
        const sendButton = screen.getByTitle('Enviar mensagem')

        fireEvent.change(input, { target: { value: 'Hello' } })
        fireEvent.click(sendButton)

        await waitFor(() => {
            expect(screen.getByText('Bot response')).toBeInTheDocument()
        })

        expect(mockFetch).toHaveBeenCalledWith('/api/chat/send', {
            method: 'POST',
            body: expect.any(FormData)
        })
    })

    it('handles message sending with file', async () => {
        mockFetch.mockResolvedValueOnce({
            json: () => Promise.resolve({
                success: true,
                message: {
                    id: 'bot-1',
                    text: 'File processed',
                    sender: 'bot',
                    timestamp: new Date(),
                    status: 'sent'
                }
            })
        })

        render(<Chat />)

        const fileInput = document.querySelector('input[type="file"]') as HTMLInputElement
        const file = new File(['test content'], 'test.pdf', { type: 'application/pdf' })

        await userEvent.upload(fileInput, file)

        // Should show file attachment
        await waitFor(() => {
            expect(screen.getByText('test.pdf')).toBeInTheDocument()
        })

        const sendButton = screen.getByTitle('Enviar mensagem')
        fireEvent.click(sendButton)

        // Should send file with message
        expect(mockFetch).toHaveBeenCalledWith('/api/chat/send', {
            method: 'POST',
            body: expect.any(FormData)
        })

        const formData = mockFetch.mock.calls[0][1].body as FormData
        expect(formData.get('file')).toBe(file)
    })

    it('handles API errors correctly', async () => {
        mockFetch.mockResolvedValueOnce({
            json: () => Promise.resolve({
                success: false,
                error: 'Server error'
            })
        })

        render(<Chat />)

        const input = screen.getByPlaceholderText('Digite sua mensagem... (Enter para enviar, Shift+Enter para quebra de linha)')
        const sendButton = screen.getByTitle('Enviar mensagem')

        fireEvent.change(input, { target: { value: 'Test message' } })
        fireEvent.click(sendButton)

        // Should show error message
        await waitFor(() => {
            expect(screen.getByText('Server error')).toBeInTheDocument()
        })
    })

    it('handles network errors', async () => {
        mockFetch.mockRejectedValueOnce(new Error('Network error'))

        render(<Chat />)

        const input = screen.getByPlaceholderText('Digite sua mensagem... (Enter para enviar, Shift+Enter para quebra de linha)')
        const sendButton = screen.getByTitle('Enviar mensagem')

        fireEvent.change(input, { target: { value: 'Test message' } })
        fireEvent.click(sendButton)

        await waitFor(() => {
            expect(screen.getByText('Network error')).toBeInTheDocument()
        })
    })

    it('shows error recovery message after error', async () => {
        mockFetch.mockRejectedValueOnce(new Error('Test error'))

        render(<Chat />)

        const input = screen.getByPlaceholderText('Digite sua mensagem... (Enter para enviar, Shift+Enter para quebra de linha)')
        const sendButton = screen.getByTitle('Enviar mensagem')

        fireEvent.change(input, { target: { value: 'Test message' } })
        fireEvent.click(sendButton)

        // Wait for error message
        await waitFor(() => {
            expect(screen.getByText('Test error')).toBeInTheDocument()
        })

        // Wait for recovery message
        await waitFor(() => {
            expect(screen.getByText(/Desculpe, ocorreu um erro/)).toBeInTheDocument()
        }, { timeout: 1000 })
    })

    it('allows dismissing error messages', async () => {
        mockFetch.mockRejectedValueOnce(new Error('Dismissible error'))

        render(<Chat />)

        const input = screen.getByPlaceholderText('Digite sua mensagem... (Enter para enviar, Shift+Enter para quebra de linha)')
        const sendButton = screen.getByTitle('Enviar mensagem')

        fireEvent.change(input, { target: { value: 'Test message' } })
        fireEvent.click(sendButton)

        // Wait for error to appear
        await waitFor(() => {
            expect(screen.getByText('Dismissible error')).toBeInTheDocument()
        })

        // Find and click dismiss button
        const dismissButton = screen.getByText('✕')
        await userEvent.click(dismissButton)

        // Error should be dismissed
        expect(screen.queryByText('Dismissible error')).not.toBeInTheDocument()
    })

    it('disables input while loading', async () => {
        // Mock a delayed response
        mockFetch.mockImplementationOnce(() =>
            new Promise(resolve =>
                setTimeout(() => resolve({
                    json: () => Promise.resolve({
                        success: true,
                        message: {
                            id: 'bot-1',
                            text: 'Response',
                            sender: 'bot',
                            timestamp: new Date(),
                            status: 'sent'
                        }
                    })
                }), 100)
            )
        )

        render(<Chat />)

        const input = screen.getByPlaceholderText('Digite sua mensagem... (Enter para enviar, Shift+Enter para quebra de linha)')
        const sendButton = screen.getByTitle('Enviar mensagem')

        fireEvent.change(input, { target: { value: 'Test message' } })
        fireEvent.click(sendButton)

        // Input should be disabled while loading
        await waitFor(() => {
            expect(input).toBeDisabled()
            expect(sendButton).toBeDisabled()
        })
    })

    it('generates unique message IDs', async () => {
        let botCounter = 0
        mockFetch.mockImplementation(() => {
            botCounter++
            return Promise.resolve({
                json: () => Promise.resolve({
                    success: true,
                    message: {
                        id: `bot-${botCounter}`,
                        text: `Response ${botCounter}`,
                        sender: 'bot',
                        timestamp: new Date(),
                        status: 'sent'
                    }
                })
            })
        })

        render(<Chat />)

        const input = screen.getByPlaceholderText('Digite sua mensagem... (Enter para enviar, Shift+Enter para quebra de linha)')
        const sendButton = screen.getByTitle('Enviar mensagem')

        // Send two messages
        fireEvent.change(input, { target: { value: 'Message 1' } })
        fireEvent.click(sendButton)

        fireEvent.change(input, { target: { value: 'Message 2' } })
        fireEvent.click(sendButton)

        await waitFor(() => {
            expect(screen.getByText('Message 1')).toBeInTheDocument()
            expect(screen.getByText('Message 2')).toBeInTheDocument()
            expect(screen.getByText(/Response/)).toBeInTheDocument()
        })
    })
})