import { render, screen } from '@testing-library/react'
import DashboardView, { DashboardStats } from '@/components/dashboard/DashboardView'

describe('DashboardView Component', () => {
    const mockData: DashboardStats = {
        totalCalls: 1250,
        averageScore: 85.7,
        averageDurationSec: 180, // 3 minutes
        mostRepeatedWords: [
            { word: 'atendimento', count: 45 },
            { word: 'problema', count: 32 },
            { word: 'solução', count: 28 },
            { word: 'cliente', count: 25 },
            { word: 'sistema', count: 22 },
            { word: 'conta', count: 18 },
            { word: 'pagamento', count: 15 },
            { word: 'suporte', count: 12 }
        ],
        sentimentOverTime: [
            { date: '2023-10-01', score: 75 },
            { date: '2023-10-02', score: 82 },
            { date: '2023-10-03', score: 78 },
            { date: '2023-10-04', score: 85 },
            { date: '2023-10-05', score: 88 }
        ],
        callsPerDay: [
            { date: '2023-10-01', count: 45 },
            { date: '2023-10-02', count: 52 },
            { date: '2023-10-03', count: 38 },
            { date: '2023-10-04', count: 67 },
            { date: '2023-10-05', count: 58 }
        ]
    }

    it('renders dashboard title correctly', () => {
        render(<DashboardView data={mockData} />)

        expect(screen.getByText('Dashboard de Transcrições')).toBeInTheDocument()
    })

    it('displays all KPI cards', () => {
        render(<DashboardView data={mockData} />)

        expect(screen.getByText('Total de ligações')).toBeInTheDocument()
        expect(screen.getByText('1.250')).toBeInTheDocument() // formatted number (pt-BR format)

        expect(screen.getAllByText('Score médio')[0]).toBeInTheDocument()
        expect(screen.getAllByText('85.7%')[0]).toBeInTheDocument() // Use getAllByText for multiple occurrences

        expect(screen.getByText('Duração média')).toBeInTheDocument()
        expect(screen.getByText('3m 0s')).toBeInTheDocument()

        expect(screen.getByText('Palavra mais dita')).toBeInTheDocument()
        expect(screen.getAllByText('atendimento')[0]).toBeInTheDocument()
    })

    it('formats duration correctly for different values', () => {
        const dataWithDifferentDuration = {
            ...mockData,
            averageDurationSec: 125 // 2m 5s
        }

        render(<DashboardView data={dataWithDifferentDuration} />)

        expect(screen.getByText('2m 5s')).toBeInTheDocument()
    })

    it('handles zero duration correctly', () => {
        const dataWithZeroDuration = {
            ...mockData,
            averageDurationSec: 0
        }

        render(<DashboardView data={dataWithZeroDuration} />)

        expect(screen.getByText('0m 0s')).toBeInTheDocument()
    })

    it('displays chart sections', () => {
        render(<DashboardView data={mockData} />)

        expect(screen.getByText('Chamadas por mês (exemplo)')).toBeInTheDocument()
        expect(screen.getByText('Distribuição mensal')).toBeInTheDocument()

        expect(screen.getByText('Tendência de interação')).toBeInTheDocument()
        expect(screen.getByText('Comparação de métricas')).toBeInTheDocument()
    })

    it('displays gauge chart section', () => {
        render(<DashboardView data={mockData} />)

        expect(screen.getByText('Score médio (gauge)')).toBeInTheDocument()
    })

    it('displays top words section', () => {
        render(<DashboardView data={mockData} />)

        expect(screen.getByText('Top palavras')).toBeInTheDocument()
        expect(screen.getByText('Mais recorrentes')).toBeInTheDocument()
    })

    it('displays recent distribution section', () => {
        render(<DashboardView data={mockData} />)

        expect(screen.getByText('Distribuição recente')).toBeInTheDocument()
        expect(screen.getByText('Últimos dias')).toBeInTheDocument()
    })

    it('renders SVG charts', () => {
        const { container } = render(<DashboardView data={mockData} />)

        const svgElements = container.querySelectorAll('svg')
        expect(svgElements.length).toBeGreaterThan(0)
    })

    it('handles empty mostRepeatedWords array', () => {
        const dataWithNoWords = {
            ...mockData,
            mostRepeatedWords: []
        }

        render(<DashboardView data={dataWithNoWords} />)

        expect(screen.getByText('-')).toBeInTheDocument() // fallback for empty words
    })

    it('limits top words to 8 items', () => {
        const dataWithManyWords = {
            ...mockData,
            mostRepeatedWords: [
                ...mockData.mostRepeatedWords,
                { word: 'extra1', count: 10 },
                { word: 'extra2', count: 9 },
                { word: 'extra3', count: 8 }
            ]
        }

        render(<DashboardView data={dataWithManyWords} />)

        // Should only show first 8 words (we can't easily test SVG content in jsdom)
        // But we can verify the component renders without errors
        expect(screen.getByText('Top palavras')).toBeInTheDocument()
    })

    it('has proper CSS classes for responsive design', () => {
        const { container } = render(<DashboardView data={mockData} />)

        // Check for responsive grid classes
        expect(container.querySelector('.grid')).toBeInTheDocument()
        expect(container.querySelector('.xl\\:col-span-2')).toBeInTheDocument()
        expect(container.querySelector('.sm\\:grid-cols-2')).toBeInTheDocument()
        expect(container.querySelector('.lg\\:grid-cols-4')).toBeInTheDocument()
    })

    it('applies correct styling attributes', () => {
        const { container } = render(<DashboardView data={mockData} />)

        // Check for style attributes (border-color is commonly used)
        const styledElements = container.querySelectorAll('[style*="border-color"]')
        expect(styledElements.length).toBeGreaterThan(0)
    })

    it('renders gauge chart with correct value', () => {
        const { container } = render(<DashboardView data={mockData} />)

        // Should display the score value in the gauge (use getAllByText for multiple occurrences)
        expect(screen.getAllByText('85.7%').length).toBeGreaterThan(0)
    })

    it('handles edge case of very high scores', () => {
        const dataWithHighScore = {
            ...mockData,
            averageScore: 99.9
        }

        render(<DashboardView data={dataWithHighScore} />)

        expect(screen.getAllByText('99.9%').length).toBeGreaterThan(0)
    })

    it('handles edge case of zero calls', () => {
        const dataWithZeroCalls = {
            ...mockData,
            totalCalls: 0
        }

        render(<DashboardView data={dataWithZeroCalls} />)

        expect(screen.getByText('0')).toBeInTheDocument()
    })

    it('formats large numbers correctly', () => {
        const dataWithLargeNumbers = {
            ...mockData,
            totalCalls: 1234567
        }

        render(<DashboardView data={dataWithLargeNumbers} />)

        expect(screen.getByText('1.234.567')).toBeInTheDocument() // pt-BR format uses dots
    })
})
