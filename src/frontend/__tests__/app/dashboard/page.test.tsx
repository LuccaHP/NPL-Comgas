import { render, screen } from '@testing-library/react'
import DashboardPage from '../../../app/dashboard/page'

// Mock the components
jest.mock('../../../components/AppShell', () =>
    ({ children, fullWidth }: any) => (
        <div data-testid="app-shell" data-full-width={fullWidth}>
            {children}
        </div>
    )
)

jest.mock('../../../components/dashboard/DashboardView', () =>
    ({ data }: any) => (
        <div data-testid="dashboard-view">
            Dashboard View with data: {JSON.stringify(data).substring(0, 50)}...
        </div>
    )
)

// Mock the mock data
jest.mock('../../../components/dashboard/mock-data', () => ({
    totalCalls: 1250,
    averageScore: 85.7,
    averageDuration: 180,
    mostSpokenWord: 'atendimento'
}))

describe('Dashboard Page', () => {
    it('renders AppShell with DashboardView component', () => {
        render(<DashboardPage />)

        expect(screen.getByTestId('app-shell')).toBeInTheDocument()
        expect(screen.getByTestId('dashboard-view')).toBeInTheDocument()
    })

    it('renders main element with correct classes', () => {
        render(<DashboardPage />)

        const mainElement = screen.getByRole('main')
        expect(mainElement).toHaveClass('flex-1', 'flex', 'flex-col', 'min-h-0')
    })

    it('passes fullWidth prop to AppShell', () => {
        render(<DashboardPage />)

        const appShell = screen.getByTestId('app-shell')
        expect(appShell).toHaveAttribute('data-full-width', 'true')
    })

    it('passes mock data to DashboardView', () => {
        render(<DashboardPage />)

        const dashboardView = screen.getByTestId('dashboard-view')
        expect(dashboardView).toHaveTextContent('totalCalls')
        expect(dashboardView).toHaveTextContent('1250')
    })

    it('contains DashboardView component within main element', () => {
        render(<DashboardPage />)

        const mainElement = screen.getByRole('main')
        const dashboardView = screen.getByTestId('dashboard-view')

        expect(mainElement).toContainElement(dashboardView)
    })

    it('has correct component hierarchy', () => {
        render(<DashboardPage />)

        const appShell = screen.getByTestId('app-shell')
        const mainElement = screen.getByRole('main')
        const dashboardView = screen.getByTestId('dashboard-view')

        expect(appShell).toContainElement(mainElement)
        expect(mainElement).toContainElement(dashboardView)
    })

    it('uses mock data with expected structure', () => {
        const mockData = require('../../../components/dashboard/mock-data')

        expect(mockData).toHaveProperty('totalCalls')
        expect(mockData).toHaveProperty('averageScore')
        expect(mockData).toHaveProperty('averageDuration')
        expect(mockData).toHaveProperty('mostSpokenWord')
    })
})
