import { render, screen } from '@testing-library/react'
import Home from '../../app/page'

// Mock the components
jest.mock('../../components/AppShell', () =>
    ({ children, fullWidth }: any) => (
        <div data-testid="app-shell" {...(fullWidth !== undefined && { 'data-full-width': fullWidth })}>
            {children}
        </div>
    )
)

jest.mock('../../components/Chat', () =>
    () => <div data-testid="chat-component">Chat Component</div>
)

describe('Home Page', () => {
    it('renders AppShell with Chat component', () => {
        render(<Home />)

        expect(screen.getByTestId('app-shell')).toBeInTheDocument()
        expect(screen.getByTestId('chat-component')).toBeInTheDocument()
    })

    it('renders main element with correct classes', () => {
        render(<Home />)

        const mainElement = screen.getByRole('main')
        expect(mainElement).toHaveClass('flex-1', 'flex', 'flex-col', 'min-h-0')
    })

    it('does not pass fullWidth prop to AppShell', () => {
        render(<Home />)

        const appShell = screen.getByTestId('app-shell')
        expect(appShell).not.toHaveAttribute('data-full-width')
    })

    it('contains Chat component within main element', () => {
        render(<Home />)

        const mainElement = screen.getByRole('main')
        const chatComponent = screen.getByTestId('chat-component')

        expect(mainElement).toContainElement(chatComponent)
    })

    it('has correct component hierarchy', () => {
        render(<Home />)

        const appShell = screen.getByTestId('app-shell')
        const mainElement = screen.getByRole('main')
        const chatComponent = screen.getByTestId('chat-component')

        expect(appShell).toContainElement(mainElement)
        expect(mainElement).toContainElement(chatComponent)
    })
})
