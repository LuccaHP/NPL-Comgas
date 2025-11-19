import { render, screen, fireEvent, waitFor } from '@testing-library/react'
import userEvent from '@testing-library/user-event'
import AppShell from '../../components/AppShell'

// Mock dos componentes filhos
jest.mock('../../components/Sidebar', () =>
    ({ isOpen, isMobile, onClose, onToggleCollapse, isCollapsed }: any) => (
        <div data-testid="sidebar">
            <div data-testid="sidebar-state">
                {`isOpen: ${isOpen}, isMobile: ${isMobile}, isCollapsed: ${isCollapsed}`}
            </div>
            <button data-testid="close-sidebar" onClick={onClose}>Close</button>
            <button data-testid="toggle-collapse" onClick={onToggleCollapse}>Toggle Collapse</button>
        </div>
    )
)

jest.mock('../../components/Aurora', () =>
    ({ colorStops, blend, amplitude, speed }: any) => (
        <div data-testid="aurora">
            <div data-testid="aurora-props">
                {`colorStops: ${colorStops?.join(',')}, blend: ${blend}, amplitude: ${amplitude}, speed: ${speed}`}
            </div>
        </div>
    )
)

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

// Mock window resize
Object.defineProperty(window, 'innerWidth', {
    writable: true,
    configurable: true,
    value: 1024,
})

const mockResizeEvent = (width: number) => {
    Object.defineProperty(window, 'innerWidth', {
        writable: true,
        configurable: true,
        value: width,
    })
    window.dispatchEvent(new Event('resize'))
}

describe('AppShell', () => {
    beforeEach(() => {
        // Reset window width
        Object.defineProperty(window, 'innerWidth', {
            writable: true,
            configurable: true,
            value: 1024,
        })

        // Reset document theme
        document.documentElement.removeAttribute('data-theme')
    })

    it('renders with default props', () => {
        render(
            <AppShell>
                <div data-testid="child-content">Test Content</div>
            </AppShell>
        )

        expect(screen.getByTestId('child-content')).toBeInTheDocument()
        expect(screen.getByTestId('sidebar')).toBeInTheDocument()
        expect(screen.getByTestId('aurora')).toBeInTheDocument()
        expect(screen.getByText('ChatBot Assistant — Comgás')).toBeInTheDocument()
    })

    it('renders with fullWidth prop', () => {
        const { container } = render(
            <AppShell fullWidth>
                <div data-testid="child-content">Test Content</div>
            </AppShell>
        )

        const contentContainer = container.querySelector('.w-full.flex.flex-col.min-h-full')
        expect(contentContainer).not.toHaveClass('max-w-5xl')
    })

    it('renders without fullWidth prop (default)', () => {
        const { container } = render(
            <AppShell>
                <div data-testid="child-content">Test Content</div>
            </AppShell>
        )

        const contentContainer = container.querySelector('.w-full.flex.flex-col.min-h-full')
        expect(contentContainer).toHaveClass('max-w-5xl')
    })

    it('handles sidebar toggle on mobile', async () => {
        mockResizeEvent(800) // Mobile width

        render(
            <AppShell>
                <div>Test Content</div>
            </AppShell>
        )

        await waitFor(() => {
            const sidebarState = screen.getByTestId('sidebar-state')
            expect(sidebarState).toHaveTextContent('isOpen: false, isMobile: true')
        })

        // Open sidebar
        const menuButton = screen.getByTitle('Abrir menu')
        await userEvent.click(menuButton)

        await waitFor(() => {
            const sidebarState = screen.getByTestId('sidebar-state')
            expect(sidebarState).toHaveTextContent('isOpen: true, isMobile: true')
        })

        // Close sidebar
        const closeSidebarButton = screen.getByTestId('close-sidebar')
        await userEvent.click(closeSidebarButton)

        await waitFor(() => {
            const sidebarState = screen.getByTestId('sidebar-state')
            expect(sidebarState).toHaveTextContent('isOpen: false, isMobile: true')
        })
    })

    it('handles sidebar collapse toggle', async () => {
        render(
            <AppShell>
                <div>Test Content</div>
            </AppShell>
        )

        const toggleCollapseButton = screen.getByTestId('toggle-collapse')
        await userEvent.click(toggleCollapseButton)

        await waitFor(() => {
            const sidebarState = screen.getByTestId('sidebar-state')
            expect(sidebarState).toHaveTextContent('isCollapsed: true')
        })

        // Toggle back
        await userEvent.click(toggleCollapseButton)

        await waitFor(() => {
            const sidebarState = screen.getByTestId('sidebar-state')
            expect(sidebarState).toHaveTextContent('isCollapsed: false')
        })
    })

    it('handles theme switching', async () => {
        render(
            <AppShell>
                <div>Test Content</div>
            </AppShell>
        )

        // Initially light theme
        expect(document.documentElement.getAttribute('data-theme')).toBe('light')
        expect(screen.getByTitle('Alternar tema')).toBeInTheDocument()

        // Switch to dark theme
        const themeButton = screen.getByTitle('Alternar tema')
        await userEvent.click(themeButton)

        await waitFor(() => {
            expect(document.documentElement.getAttribute('data-theme')).toBe('dark')
        })

        // Switch back to light theme
        await userEvent.click(themeButton)

        await waitFor(() => {
            expect(document.documentElement.getAttribute('data-theme')).toBe('light')
        })
    })

    it('passes correct Aurora props based on theme', async () => {
        render(
            <AppShell>
                <div>Test Content</div>
            </AppShell>
        )

        // Light theme Aurora props
        let auroraProps = screen.getByTestId('aurora-props')
        expect(auroraProps).toHaveTextContent('blend: 0.4, amplitude: 0.9, speed: 0.7')
        expect(auroraProps.textContent).toContain('#CFEFFF,#DFFBEF,#E4F4FF')

        // Switch to dark theme
        const themeButton = screen.getByTitle('Alternar tema')
        await userEvent.click(themeButton)

        await waitFor(() => {
            auroraProps = screen.getByTestId('aurora-props')
            expect(auroraProps).toHaveTextContent('blend: 0.7, amplitude: 1.1, speed: 0.7')
            expect(auroraProps.textContent).toContain('#007CBA,#01C55F,#00AEEF')
        })
    })

    it('detects mobile vs desktop correctly', async () => {
        // Desktop
        mockResizeEvent(1200)

        render(
            <AppShell>
                <div>Test Content</div>
            </AppShell>
        )

        await waitFor(() => {
            const sidebarState = screen.getByTestId('sidebar-state')
            expect(sidebarState).toHaveTextContent('isMobile: false')
        })

        // Mobile
        mockResizeEvent(800)

        await waitFor(() => {
            const sidebarState = screen.getByTestId('sidebar-state')
            expect(sidebarState).toHaveTextContent('isMobile: true')
        })
    })

    it('hides menu button on desktop', () => {
        mockResizeEvent(1200) // Desktop width

        render(
            <AppShell>
                <div>Test Content</div>
            </AppShell>
        )

        const menuButton = screen.queryByTitle('Abrir menu')
        expect(menuButton).toHaveClass('lg:hidden')
    })

    it('shows menu button on mobile', () => {
        mockResizeEvent(800) // Mobile width

        render(
            <AppShell>
                <div>Test Content</div>
            </AppShell>
        )

        const menuButton = screen.getByTitle('Abrir menu')
        expect(menuButton).toBeInTheDocument()
        expect(menuButton).toHaveClass('lg:hidden')
    })

    it('handles window resize events', async () => {
        render(
            <AppShell>
                <div>Test Content</div>
            </AppShell>
        )

        // Start desktop
        mockResizeEvent(1200)

        await waitFor(() => {
            const sidebarState = screen.getByTestId('sidebar-state')
            expect(sidebarState).toHaveTextContent('isMobile: false')
        })

        // Resize to mobile
        mockResizeEvent(600)

        await waitFor(() => {
            const sidebarState = screen.getByTestId('sidebar-state')
            expect(sidebarState).toHaveTextContent('isMobile: true')
        })
    })

    it('applies correct styling', () => {
        const { container } = render(
            <AppShell>
                <div>Test Content</div>
            </AppShell>
        )

        const mainContainer = container.querySelector('.h-screen.w-screen.flex.app-bg')
        expect(mainContainer).toBeInTheDocument()
        expect(mainContainer).toHaveStyle('color: rgb(var(--color-text))')
    })
})
