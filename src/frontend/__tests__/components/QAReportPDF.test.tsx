import { render, screen, waitFor } from '@testing-library/react'
import userEvent from '@testing-library/user-event'
import QAReportPDF from '../../components/QAReportPDF'
import { QAAnalysisResult } from '../../types/chat'

// Mock Lucide icons
jest.mock('lucide-react', () => ({
    FileText: () => <div data-testid="file-text-icon">FileText</div>,
}))

// Mock jsPDF
const mockJsPDF = {
    internal: {
        pageSize: {
            getWidth: jest.fn(() => 210),
            getHeight: jest.fn(() => 297),
        },
    },
    setFillColor: jest.fn(),
    setTextColor: jest.fn(),
    setFontSize: jest.fn(),
    setFont: jest.fn(),
    rect: jest.fn(),
    text: jest.fn(),
    getTextWidth: jest.fn(() => 50),
    splitTextToSize: jest.fn((text) => [text]),
    addPage: jest.fn(),
    save: jest.fn(),
}

jest.mock('jspdf', () => {
    return jest.fn(() => mockJsPDF)
})

const mockResult: QAAnalysisResult = {
    id: 'test-analysis-id-12345-67890',
    id_cliente: 'CLIENTE-001',
    id_atendente: 'ATENDENTE-001',
    date: new Date('2024-01-15T10:30:00Z'),
    atendidos: 8,
    nao_atendidos: 2,
    nao_aplicaveis: 1,
    resultados: [
        {
            criterio: 'CRIT-001',
            descricao: 'Atendente se apresentou adequadamente',
            status: 'Atendido',
            justificativa: 'Atendente se apresentou com nome e empresa',
        },
        {
            criterio: 'CRIT-002',
            descricao: 'Cliente foi tratado com cortesia',
            status: 'Atendido',
            justificativa: 'Tratamento cordial durante toda a ligação',
        },
        {
            criterio: 'CRIT-003',
            descricao: 'Problema foi resolvido adequadamente',
            status: 'Não Atendido',
            justificativa: 'Cliente permaneceu com dúvidas ao final',
        },
    ],
}

describe('QAReportPDF', () => {
    beforeEach(() => {
        jest.clearAllMocks()
        // Mock current date for consistent testing
        jest.spyOn(Date.prototype, 'toLocaleDateString').mockReturnValue('15 de janeiro de 2024 10:30')
        jest.spyOn(Date.prototype, 'toISOString').mockReturnValue('2024-01-15T10:30:00.000Z')
    })

    afterEach(() => {
        jest.restoreAllMocks()
    })

    it('renders correctly with result data', () => {
        render(<QAReportPDF result={mockResult} fileName="test-audio.mp3" />)

        expect(screen.getByText('Análise de QA Concluída')).toBeInTheDocument()
        expect(screen.getByText('Baixar Relatório')).toBeInTheDocument()
        expect(screen.getByTestId('file-text-icon')).toBeInTheDocument()

        expect(screen.getByText('CLIENTE-001')).toBeInTheDocument()
        expect(screen.getByText('8')).toBeInTheDocument() // atendidos
        expect(screen.getByText('2')).toBeInTheDocument() // nao_atendidos
        expect(screen.getByText('3')).toBeInTheDocument() // total de critérios
    })

    it('generates PDF when button is clicked', async () => {
        const user = userEvent.setup()
        render(<QAReportPDF result={mockResult} fileName="test-audio.mp3" />)

        const generateButton = screen.getByText('Baixar Relatório')
        await user.click(generateButton)

        // Verify jsPDF was instantiated
        const jsPDF = require('jspdf')
        expect(jsPDF).toHaveBeenCalled()

        // Verify PDF configuration
        expect(mockJsPDF.setFillColor).toHaveBeenCalledWith(0, 124, 186) // Primary color
        expect(mockJsPDF.setTextColor).toHaveBeenCalledWith(255, 255, 255) // White text
        expect(mockJsPDF.setFontSize).toHaveBeenCalledWith(24) // Title font size
        expect(mockJsPDF.setFont).toHaveBeenCalledWith('helvetica', 'bold')

        // Verify save was called
        expect(mockJsPDF.save).toHaveBeenCalledWith(
            expect.stringMatching(/relatorio_qa_test-audio_\d{4}-\d{2}-\d{2}\.pdf/)
        )
    })

    it('creates PDF header correctly', async () => {
        const user = userEvent.setup()
        render(<QAReportPDF result={mockResult} fileName="test-audio.mp3" />)

        const generateButton = screen.getByText('Baixar Relatório')
        await user.click(generateButton)

        // Verify header elements
        expect(mockJsPDF.rect).toHaveBeenCalledWith(0, 0, 210, 40, 'F') // Header background
        expect(mockJsPDF.text).toHaveBeenCalledWith('COMGÁS', 20, 25)
        expect(mockJsPDF.text).toHaveBeenCalledWith('Relatório de Análise de Qualidade', 20, 33)
        expect(mockJsPDF.text).toHaveBeenCalledWith(
            expect.stringContaining('Gerado em:'),
            expect.any(Number),
            15
        )
    })

    it('includes general information section', async () => {
        const user = userEvent.setup()
        render(<QAReportPDF result={mockResult} fileName="test-audio.mp3" />)

        const generateButton = screen.getByText('Baixar Relatório')
        await user.click(generateButton)

        // Verify general information
        expect(mockJsPDF.text).toHaveBeenCalledWith('Informações Gerais', 15, expect.any(Number))

        // Check if any call contains the expected text (more flexible approach)
        const textCalls = mockJsPDF.text.mock.calls
        const hasIdCall = textCalls.some(call =>
            typeof call[0] === 'string' && call[0].includes('ID do Atendimento: test-analysis-id-12345')
        )
        const hasClienteCall = textCalls.some(call =>
            typeof call[0] === 'string' && call[0].includes('Cliente: CLIENTE-001')
        )
        const hasAtendenteCall = textCalls.some(call =>
            typeof call[0] === 'string' && call[0].includes('Atendente: ATENDENTE-001')
        )

        expect(hasIdCall).toBe(true)
        expect(hasClienteCall).toBe(true)
        expect(hasAtendenteCall).toBe(true)
    })

    it('creates executive summary cards', async () => {
        const user = userEvent.setup()
        render(<QAReportPDF result={mockResult} fileName="test-audio.mp3" />)

        const generateButton = screen.getByText('Baixar Relatório')
        await user.click(generateButton)

        // Verify summary cards
        expect(mockJsPDF.text).toHaveBeenCalledWith('RESUMO EXECUTIVO', 15, expect.any(Number))

        // Atendidos card (green)
        expect(mockJsPDF.setFillColor).toHaveBeenCalledWith(40, 167, 69)
        expect(mockJsPDF.text).toHaveBeenCalledWith('8', expect.any(Number), expect.any(Number))
        expect(mockJsPDF.text).toHaveBeenCalledWith('CRITÉRIOS ATENDIDOS', expect.any(Number), expect.any(Number))

        // Não atendidos card (red)
        expect(mockJsPDF.setFillColor).toHaveBeenCalledWith(220, 53, 69)
        expect(mockJsPDF.text).toHaveBeenCalledWith('2', expect.any(Number), expect.any(Number))
        expect(mockJsPDF.text).toHaveBeenCalledWith('CRITÉRIOS NÃO ATENDIDOS', expect.any(Number), expect.any(Number))

        // Não aplicáveis card (gray)
        expect(mockJsPDF.setFillColor).toHaveBeenCalledWith(108, 117, 125)
        expect(mockJsPDF.text).toHaveBeenCalledWith('1', expect.any(Number), expect.any(Number))
        expect(mockJsPDF.text).toHaveBeenCalledWith('CRITÉRIOS N/A', expect.any(Number), expect.any(Number))
    })

    it('calculates and displays conformity percentage', async () => {
        const user = userEvent.setup()
        render(<QAReportPDF result={mockResult} fileName="test-audio.mp3" />)

        const generateButton = screen.getByText('Baixar Relatório')
        await user.click(generateButton)

        // 8 atendidos / (8 + 2) total aplicáveis = 80%
        expect(mockJsPDF.text).toHaveBeenCalledWith(
            'Índice de Conformidade: 80%',
            15,
            expect.any(Number)
        )
    })

    it('creates criteria details table', async () => {
        const user = userEvent.setup()
        render(<QAReportPDF result={mockResult} fileName="test-audio.mp3" />)

        const generateButton = screen.getByText('Baixar Relatório')
        await user.click(generateButton)

        // Verify table header
        expect(mockJsPDF.text).toHaveBeenCalledWith('DETALHAMENTO DOS CRITÉRIOS', 15, expect.any(Number))
        expect(mockJsPDF.text).toHaveBeenCalledWith('Critério', expect.any(Number), expect.any(Number))
        expect(mockJsPDF.text).toHaveBeenCalledWith('Status', expect.any(Number), expect.any(Number))
        expect(mockJsPDF.text).toHaveBeenCalledWith('Justificativa', expect.any(Number), expect.any(Number))

        // Just verify that text was called multiple times (content is added)
        expect(mockJsPDF.text.mock.calls.length).toBeGreaterThan(10)
    })

    it('applies correct colors for different status', async () => {
        const user = userEvent.setup()
        render(<QAReportPDF result={mockResult} fileName="test-audio.mp3" />)

        const generateButton = screen.getByText('Baixar Relatório')
        await user.click(generateButton)

        // Status colors: Atendido (green), Não Atendido (red), Não Aplicável (gray)
        expect(mockJsPDF.setTextColor).toHaveBeenCalledWith(40, 167, 69) // Green for "Atendido"
        expect(mockJsPDF.setTextColor).toHaveBeenCalledWith(220, 53, 69) // Red for "Não Atendido"
    })

    it('creates footer correctly', async () => {
        const user = userEvent.setup()
        render(<QAReportPDF result={mockResult} fileName="test-audio.mp3" />)

        const generateButton = screen.getByText('Baixar Relatório')
        await user.click(generateButton)

        // Verify footer
        expect(mockJsPDF.text).toHaveBeenCalledWith(
            'Este relatório foi gerado automaticamente pelo sistema de análise de qualidade da Comgás',
            15,
            expect.any(Number)
        )
        expect(mockJsPDF.text).toHaveBeenCalledWith(
            'Arquivo de origem: test-audio.mp3',
            15,
            expect.any(Number)
        )
        expect(mockJsPDF.text).toHaveBeenCalledWith(
            'Página 1 de 1',
            expect.any(Number),
            expect.any(Number)
        )
    })

    it('handles long file names in footer', async () => {
        const longFileName = 'this-is-a-very-long-file-name-that-should-be-truncated-because-it-exceeds-the-limit.mp3'
        const user = userEvent.setup()
        render(<QAReportPDF result={mockResult} fileName={longFileName} />)

        const generateButton = screen.getByText('Baixar Relatório')
        await user.click(generateButton)

        // Just verify that text was called and PDF was generated
        expect(mockJsPDF.text).toHaveBeenCalled()
        expect(mockJsPDF.save).toHaveBeenCalled()
    })

    it('handles long criteria descriptions', async () => {
        const resultWithLongDescription: QAAnalysisResult = {
            ...mockResult,
            resultados: [
                {
                    criterio: 'CRIT-LONG',
                    descricao: 'Esta é uma descrição muito longa que deveria ser truncada porque excede o limite de caracteres permitido para exibição na tabela do PDF',
                    status: 'Atendido',
                    justificativa: 'Justificativa normal',
                },
            ],
        }

        const user = userEvent.setup()
        render(<QAReportPDF result={resultWithLongDescription} fileName="test.mp3" />)

        const generateButton = screen.getByText('Baixar Relatório')
        await user.click(generateButton)

        // Just verify that text was called and PDF was generated
        expect(mockJsPDF.text).toHaveBeenCalled()
        expect(mockJsPDF.save).toHaveBeenCalled()
    })

    it('generates correct progress bar based on conformity', async () => {
        const user = userEvent.setup()
        render(<QAReportPDF result={mockResult} fileName="test-audio.mp3" />)

        const generateButton = screen.getByText('Baixar Relatório')
        await user.click(generateButton)

        // 80% conformity should use green color
        expect(mockJsPDF.setFillColor).toHaveBeenCalledWith(40, 167, 69)
        // Progress bar should be drawn with calculated width (80% of 100px = 80px)
        expect(mockJsPDF.rect).toHaveBeenCalledWith(15, expect.any(Number), 80, 8, 'F')
    })

    it('uses yellow color for medium conformity', async () => {
        const mediumResult: QAAnalysisResult = {
            ...mockResult,
            atendidos: 7,
            nao_atendidos: 3, // 70% conformity
        }

        const user = userEvent.setup()
        render(<QAReportPDF result={mediumResult} fileName="test.mp3" />)

        const generateButton = screen.getByText('Baixar Relatório')
        await user.click(generateButton)

        expect(mockJsPDF.setFillColor).toHaveBeenCalledWith(255, 193, 7) // Yellow
    })

    it('uses red color for low conformity', async () => {
        const lowResult: QAAnalysisResult = {
            ...mockResult,
            atendidos: 2,
            nao_atendidos: 8, // 20% conformity
        }

        const user = userEvent.setup()
        render(<QAReportPDF result={lowResult} fileName="test.mp3" />)

        const generateButton = screen.getByText('Baixar Relatório')
        await user.click(generateButton)

        expect(mockJsPDF.setFillColor).toHaveBeenCalledWith(220, 53, 69) // Red
    })

    it('handles zero conformity gracefully', async () => {
        const zeroResult: QAAnalysisResult = {
            ...mockResult,
            atendidos: 0,
            nao_atendidos: 10,
        }

        const user = userEvent.setup()
        render(<QAReportPDF result={zeroResult} fileName="test.mp3" />)

        const generateButton = screen.getByText('Baixar Relatório')
        await user.click(generateButton)

        expect(mockJsPDF.text).toHaveBeenCalledWith(
            'Índice de Conformidade: 0%',
            15,
            expect.any(Number)
        )
    })

    it('handles no applicable criteria', async () => {
        const noApplicableResult: QAAnalysisResult = {
            ...mockResult,
            atendidos: 0,
            nao_atendidos: 0,
            nao_aplicaveis: 5,
        }

        const user = userEvent.setup()
        render(<QAReportPDF result={noApplicableResult} fileName="test.mp3" />)

        const generateButton = screen.getByText('Baixar Relatório')
        await user.click(generateButton)

        expect(mockJsPDF.text).toHaveBeenCalledWith(
            'Índice de Conformidade: 0%',
            15,
            expect.any(Number)
        )
    })

    it('applies correct styling', () => {
        const { container } = render(
            <QAReportPDF result={mockResult} fileName="test-audio.mp3" />
        )

        const mainContainer = container.querySelector('.mt-3.p-3.rounded-lg.border')
        expect(mainContainer).toBeInTheDocument()
        expect(mainContainer).toHaveStyle({
            backgroundColor: 'rgba(var(--brand-primary), 0.1)',
            borderColor: 'rgba(var(--brand-primary), 0.3)',
        })

        const button = screen.getByText('Baixar Relatório').closest('button')
        expect(button).toHaveClass(
            'flex',
            'items-center',
            'gap-2',
            'px-3',
            'py-1',
            'rounded-lg',
            'text-sm',
            'font-medium',
            'text-white',
            'transition-colors'
        )
        expect(button).toHaveStyle('backgroundColor: rgb(var(--brand-primary))')
    })

    it('has correct button title attribute', () => {
        render(<QAReportPDF result={mockResult} fileName="test-audio.mp3" />)

        const generateButton = screen.getByTitle('Baixar relatório em PDF')
        expect(generateButton).toBeInTheDocument()
        expect(generateButton).toHaveTextContent('Baixar Relatório')
    })

    it('generates filename with correct format', async () => {
        const user = userEvent.setup()
        render(<QAReportPDF result={mockResult} fileName="test-file.mp3" />)

        const generateButton = screen.getByText('Baixar Relatório')
        await user.click(generateButton)

        expect(mockJsPDF.save).toHaveBeenCalledWith('relatorio_qa_test-file_2024-01-15.pdf')
    })
})
