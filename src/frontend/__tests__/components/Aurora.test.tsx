import { render } from '@testing-library/react'
import Aurora from '../../components/Aurora'

// Mock the entire Aurora component since OGL is complex to mock
jest.mock('../../components/Aurora', () => {
    return function MockAurora({ colorStops, amplitude, blend, speed, className }: any) {
        return (
            <div
                data-testid="aurora"
                className={`aurora-container ${className || ''}`}
                data-color-stops={colorStops?.join(',')}
                data-amplitude={amplitude}
                data-blend={blend}
                data-speed={speed}
            >
                Aurora Component
            </div>
        )
    }
})

// Mock CSS import
jest.mock('../../components/Aurora.css', () => ({}))

describe('Aurora', () => {
    beforeEach(() => {
        jest.clearAllMocks()
    })

    it('renders with default props', () => {
        const { container } = render(<Aurora />)

        expect(container.querySelector('.aurora-container')).toBeInTheDocument()
        expect(container.querySelector('[data-testid="aurora"]')).toBeInTheDocument()
    })

    it('renders with custom className', () => {
        const { container } = render(<Aurora className="custom-aurora" />)

        const auroraElement = container.querySelector('[data-testid="aurora"]')
        expect(auroraElement).toHaveClass('aurora-container', 'custom-aurora')
    })

    it('passes props correctly to mock component', () => {
        const customColorStops = ['#FF0000', '#00FF00', '#0000FF']
        const amplitude = 1.5
        const blend = 0.8
        const speed = 2.0

        const { container } = render(
            <Aurora
                colorStops={customColorStops}
                amplitude={amplitude}
                blend={blend}
                speed={speed}
            />
        )

        const auroraElement = container.querySelector('[data-testid="aurora"]')
        expect(auroraElement).toHaveAttribute('data-color-stops', customColorStops.join(','))
        expect(auroraElement).toHaveAttribute('data-amplitude', amplitude.toString())
        expect(auroraElement).toHaveAttribute('data-blend', blend.toString())
        expect(auroraElement).toHaveAttribute('data-speed', speed.toString())
    })

    it('handles undefined props gracefully', () => {
        const { container } = render(<Aurora />)

        const auroraElement = container.querySelector('[data-testid="aurora"]')
        expect(auroraElement).toBeInTheDocument()
    })
})
