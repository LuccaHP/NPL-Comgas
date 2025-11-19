import { render, screen } from '@testing-library/react'
import MessageList from '../../components/MessageList'
import { Message as ChatMessage } from '../../types/chat'

// Mock Next.js Image component
jest.mock('next/image', () => {
    return function MockImage({ src, alt, ...props }: any) {
        return <img src={src} alt={alt} {...props} />
    }
})

// Mock Message component to keep it simple
jest.mock('../../components/Message', () =>
    ({ message }: any) => (
        <div data-testid={`message-${message.id}`}>
            {message.text} - {message.sender}
        </div>
    )
)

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


describe('MessageList Component (Real)', () => {
    const mockMessages: ChatMessage[] = [
        {
            id: 'msg_1',
            text: 'Hello',
            sender: 'user',
            timestamp: new Date('2024-01-01T10:00:00Z'),
            status: 'sent',
        },
        {
            id: 'msg_2',
            text: 'Hi there!',
            sender: 'bot',
            timestamp: new Date('2024-01-01T10:01:00Z'),
            status: 'sent',
        },
    ]

    beforeEach(() => {
        jest.clearAllMocks()
    })

    it('renders empty state when no messages', () => {
        render(<MessageList messages={[]} isLoading={false} />)

        expect(screen.getByText('Bem-vindo ao ChatBot!')).toBeInTheDocument()
        expect(screen.getByText('Envie uma mensagem para começar a conversa. Você também pode anexar arquivos.')).toBeInTheDocument()
        expect(screen.getByAltText('Congas Logo')).toBeInTheDocument()
    })

    it('renders messages when provided', () => {
        render(<MessageList messages={mockMessages} isLoading={false} />)

        expect(screen.getByTestId('message-msg_1')).toBeInTheDocument()
        expect(screen.getByTestId('message-msg_2')).toBeInTheDocument()
        expect(screen.getByText('Hello - user')).toBeInTheDocument()
        expect(screen.getByText('Hi there! - bot')).toBeInTheDocument()
    })

    it('renders loading indicator when loading', () => {
        render(<MessageList messages={mockMessages} isLoading={true} />)

        // Should show messages
        expect(screen.getByTestId('message-msg_1')).toBeInTheDocument()
        expect(screen.getByTestId('message-msg_2')).toBeInTheDocument()

        // Should show loading dots
        const loadingDots = screen.getAllByText('', { selector: '.animate-bounce' })
        expect(loadingDots.length).toBe(3)
    })

    it('does not render loading indicator when not loading', () => {
        render(<MessageList messages={mockMessages} isLoading={false} />)

        const loadingDots = screen.queryAllByText('', { selector: '.animate-bounce' })
        expect(loadingDots.length).toBe(0)
    })

    it('scrolls to bottom when messages change', () => {
        const { rerender } = render(<MessageList messages={[mockMessages[0]]} isLoading={false} />)

        expect(Element.prototype.scrollIntoView).toHaveBeenCalled()

        // Add another message
        rerender(<MessageList messages={mockMessages} isLoading={false} />)

        expect(Element.prototype.scrollIntoView).toHaveBeenCalledTimes(2)
    })

    it('renders with correct container structure', () => {
        const { container } = render(<MessageList messages={mockMessages} isLoading={false} />)

        const mainContainer = container.querySelector('.flex-1.overflow-y-auto.scrollbar-thin')
        expect(mainContainer).toBeInTheDocument()

        const innerContainer = container.querySelector('.min-h-full.flex.flex-col.justify-end')
        expect(innerContainer).toBeInTheDocument()
    })

    it('renders empty state with correct styling', () => {
        render(<MessageList messages={[]} isLoading={false} />)

        const emptyStateContainer = screen.getByText('Bem-vindo ao ChatBot!').closest('.text-center')
        expect(emptyStateContainer).toBeInTheDocument()

        const logoContainer = screen.getByAltText('Congas Logo').closest('.w-16.h-16')
        expect(logoContainer).toBeInTheDocument()
    })

    it('renders loading state with bot avatar', () => {
        render(<MessageList messages={mockMessages} isLoading={true} />)

        // Should show messages
        expect(screen.getByTestId('message-msg_1')).toBeInTheDocument()
        expect(screen.getByTestId('message-msg_2')).toBeInTheDocument()

        // Check that we have loading dots (this is the main indicator of loading state)
        const loadingDots = screen.getAllByText('', { selector: '.animate-bounce' })
        expect(loadingDots.length).toBe(3)

        // Should have at least one Congas Logo (in loading indicator)
        const loadingContainers = screen.getAllByAltText('Congas Logo')
        expect(loadingContainers.length).toBeGreaterThanOrEqual(1)
    })

    it('applies correct CSS classes for scrolling', () => {
        const { container } = render(<MessageList messages={mockMessages} isLoading={false} />)

        const scrollContainer = container.querySelector('.overflow-y-auto')
        expect(scrollContainer).toHaveClass('scrollbar-thin')
    })

    it('renders messages in correct order', () => {
        render(<MessageList messages={mockMessages} isLoading={false} />)

        const messageElements = screen.getAllByTestId(/message-/)
        expect(messageElements).toHaveLength(2)
        expect(messageElements[0]).toHaveAttribute('data-testid', 'message-msg_1')
        expect(messageElements[1]).toHaveAttribute('data-testid', 'message-msg_2')
    })

    it('handles single message correctly', () => {
        render(<MessageList messages={[mockMessages[0]]} isLoading={false} />)

        expect(screen.getByTestId('message-msg_1')).toBeInTheDocument()
        expect(screen.queryByTestId('message-msg_2')).not.toBeInTheDocument()
    })

    it('handles loading with empty messages', () => {
        render(<MessageList messages={[]} isLoading={true} />)

        // Should show empty state, not loading dots
        expect(screen.getByText('Bem-vindo ao ChatBot!')).toBeInTheDocument()
        expect(screen.queryAllByText('', { selector: '.animate-bounce' })).toHaveLength(0)
    })

    it('renders with transparent background', () => {
        const { container } = render(<MessageList messages={mockMessages} isLoading={false} />)

        const mainContainer = container.querySelector('.flex-1.overflow-y-auto')
        expect(mainContainer).toBeInTheDocument()
        // Check that the element has the style attribute with transparent background
        expect(mainContainer).toHaveAttribute('style', expect.stringContaining('background-color: transparent'))
    })

    it('has proper ref setup for scrolling', () => {
        render(<MessageList messages={mockMessages} isLoading={false} />)

        // The component should call scrollIntoView on mount
        expect(Element.prototype.scrollIntoView).toHaveBeenCalledWith({ behavior: 'smooth' })
    })
})