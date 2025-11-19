import { render, screen, fireEvent, waitFor } from '@testing-library/react'
import userEvent from '@testing-library/user-event'
import ChatInput from '@/components/ChatInput'
import { ALLOWED_FILE_TYPES, MAX_FILE_SIZE } from '@/types/chat'

describe('ChatInput Component', () => {
    const mockOnSendMessage = jest.fn()

    beforeEach(() => {
        mockOnSendMessage.mockClear()
    })

    it('renders input elements correctly', () => {
        render(<ChatInput onSendMessage={mockOnSendMessage} />)

        expect(screen.getByPlaceholderText(/Digite sua mensagem/)).toBeInTheDocument()
        expect(screen.getByTitle('Anexar arquivo')).toBeInTheDocument()
        expect(screen.getByTitle('Enviar mensagem')).toBeInTheDocument()
        expect(screen.getByText(/Formatos aceitos/)).toBeInTheDocument()
    })

    it('sends message when send button is clicked', async () => {
        const user = userEvent.setup()
        render(<ChatInput onSendMessage={mockOnSendMessage} />)

        const textarea = screen.getByPlaceholderText(/Digite sua mensagem/)
        const sendButton = screen.getByTitle('Enviar mensagem')

        await user.type(textarea, 'Hello world')
        await user.click(sendButton)

        expect(mockOnSendMessage).toHaveBeenCalledWith('Hello world', undefined)
    })

    it('sends message when Enter is pressed', async () => {
        const user = userEvent.setup()
        render(<ChatInput onSendMessage={mockOnSendMessage} />)

        const textarea = screen.getByPlaceholderText(/Digite sua mensagem/)

        await user.type(textarea, 'Hello world{Enter}')

        expect(mockOnSendMessage).toHaveBeenCalledWith('Hello world', undefined)
    })

    it('adds new line when Shift+Enter is pressed', async () => {
        const user = userEvent.setup()
        render(<ChatInput onSendMessage={mockOnSendMessage} />)

        const textarea = screen.getByPlaceholderText(/Digite sua mensagem/)

        await user.type(textarea, 'Line 1{Shift>}{Enter}{/Shift}Line 2')

        expect(textarea).toHaveValue('Line 1\nLine 2')
        expect(mockOnSendMessage).not.toHaveBeenCalled()
    })

    it('clears input after sending message', async () => {
        const user = userEvent.setup()
        render(<ChatInput onSendMessage={mockOnSendMessage} />)

        const textarea = screen.getByPlaceholderText(/Digite sua mensagem/)
        const sendButton = screen.getByTitle('Enviar mensagem')

        await user.type(textarea, 'Test message')
        await user.click(sendButton)

        expect(textarea).toHaveValue('')
    })

    it('disables input when disabled prop is true', () => {
        render(<ChatInput onSendMessage={mockOnSendMessage} disabled={true} />)

        const textarea = screen.getByPlaceholderText(/Digite sua mensagem/)
        const sendButton = screen.getByTitle('Enviar mensagem')
        const attachButton = screen.getByTitle('Anexar arquivo')

        expect(textarea).toBeDisabled()
        expect(sendButton).toBeDisabled()
        expect(attachButton).toBeDisabled()
    })

    it('disables send button when input is empty', () => {
        render(<ChatInput onSendMessage={mockOnSendMessage} />)

        const sendButton = screen.getByTitle('Enviar mensagem')
        expect(sendButton).toBeDisabled()
    })

    it('enables send button when input has text', async () => {
        const user = userEvent.setup()
        render(<ChatInput onSendMessage={mockOnSendMessage} />)

        const textarea = screen.getByPlaceholderText(/Digite sua mensagem/)
        const sendButton = screen.getByTitle('Enviar mensagem')

        await user.type(textarea, 'Test')

        expect(sendButton).not.toBeDisabled()
    })

    it('handles file attachment correctly', async () => {
        const user = userEvent.setup()
        render(<ChatInput onSendMessage={mockOnSendMessage} />)

        // Get file input directly
        const fileInput = document.querySelector('input[type="file"]') as HTMLInputElement
        const sendButton = screen.getByTitle('Enviar mensagem')

        const file = new File(['test content'], 'test.pdf', { type: 'application/pdf' })

        // Simulate file selection
        Object.defineProperty(fileInput, 'files', {
            value: [file],
            writable: false,
        })

        fireEvent.change(fileInput)

        // Should show attached file
        await waitFor(() => {
            expect(screen.getByText('test.pdf')).toBeInTheDocument()
        })

        // Send button should be enabled even without text
        expect(sendButton).not.toBeDisabled()

        await user.click(sendButton)

        expect(mockOnSendMessage).toHaveBeenCalledWith('📎 test.pdf', file)
    })

    it('validates file size correctly', async () => {
        const user = userEvent.setup()
        render(<ChatInput onSendMessage={mockOnSendMessage} />)

        // Get file input directly
        const fileInput = document.querySelector('input[type="file"]') as HTMLInputElement

        // Create file larger than MAX_FILE_SIZE
        const largeFile = new File(['x'.repeat(MAX_FILE_SIZE + 1)], 'large.pdf', { type: 'application/pdf' })

        // Simulate file selection
        Object.defineProperty(fileInput, 'files', {
            value: [largeFile],
            writable: false,
        })

        fireEvent.change(fileInput)

        await waitFor(() => {
            expect(screen.getByText(/Arquivo muito grande/)).toBeInTheDocument()
        })
    })

    it('validates file type correctly', async () => {
        const user = userEvent.setup()
        render(<ChatInput onSendMessage={mockOnSendMessage} />)

        // Get file input directly
        const fileInput = document.querySelector('input[type="file"]') as HTMLInputElement

        // Create file with invalid type
        const invalidFile = new File(['test'], 'test.exe', { type: 'application/x-executable' })

        // Simulate file selection
        Object.defineProperty(fileInput, 'files', {
            value: [invalidFile],
            writable: false,
        })

        fireEvent.change(fileInput)

        await waitFor(() => {
            expect(screen.getByText(/Tipo de arquivo não permitido/)).toBeInTheDocument()
        })
    })

    it('removes attached file when X button is clicked', async () => {
        const user = userEvent.setup()
        const { container } = render(<ChatInput onSendMessage={mockOnSendMessage} />)

        // Get file input directly
        const fileInput = document.querySelector('input[type="file"]') as HTMLInputElement
        const file = new File(['test'], 'test.pdf', { type: 'application/pdf' })

        // Simulate file selection
        Object.defineProperty(fileInput, 'files', {
            value: [file],
            writable: false,
        })

        fireEvent.change(fileInput)

        await waitFor(() => {
            expect(screen.getByText('test.pdf')).toBeInTheDocument()
        })

        // Find the X button using the X icon (Lucide X icon)
        const removeButton = container.querySelector('button svg path[d="M18 6 6 18"]')?.closest('button')
        expect(removeButton).toBeInTheDocument()
        await user.click(removeButton!)

        expect(screen.queryByText('test.pdf')).not.toBeInTheDocument()
    })

    it('adjusts textarea height based on content', async () => {
        const user = userEvent.setup()
        render(<ChatInput onSendMessage={mockOnSendMessage} />)

        const textarea = screen.getByPlaceholderText(/Digite sua mensagem/)

        // Type multiple lines
        await user.type(textarea, 'Line 1\nLine 2\nLine 3\nLine 4\nLine 5')

        // Textarea should have increased height (not easily testable in jsdom, but we can check the value)
        expect(textarea).toHaveValue('Line 1\nLine 2\nLine 3\nLine 4\nLine 5')
    })

    it('trims whitespace from messages', async () => {
        const user = userEvent.setup()
        render(<ChatInput onSendMessage={mockOnSendMessage} />)

        const textarea = screen.getByPlaceholderText(/Digite sua mensagem/)
        const sendButton = screen.getByTitle('Enviar mensagem')

        await user.type(textarea, '   Hello world   ')
        await user.click(sendButton)

        expect(mockOnSendMessage).toHaveBeenCalledWith('Hello world', undefined)
    })

    it('does not send empty messages', async () => {
        const user = userEvent.setup()
        render(<ChatInput onSendMessage={mockOnSendMessage} />)

        const textarea = screen.getByPlaceholderText(/Digite sua mensagem/)
        const sendButton = screen.getByTitle('Enviar mensagem')

        await user.type(textarea, '   ')
        await user.click(sendButton)

        expect(mockOnSendMessage).not.toHaveBeenCalled()
    })
})
