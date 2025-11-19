import { render } from '@testing-library/react'
import RootLayout from '../../app/layout'

// Mock Next.js font
jest.mock('next/font/google', () => ({
    Inter: jest.fn(() => ({
        className: 'inter-font-class'
    }))
}))

describe('RootLayout', () => {
    it('renders html with correct lang attribute', () => {
        const { container } = render(
            <RootLayout>
                <div>Test content</div>
            </RootLayout>
        )

        const htmlElement = container.querySelector('html')
        expect(htmlElement).toHaveAttribute('lang', 'pt-BR')
    })

    it('renders body with Inter font class', () => {
        const { container } = render(
            <RootLayout>
                <div>Test content</div>
            </RootLayout>
        )

        const bodyElement = container.querySelector('body')
        expect(bodyElement).toHaveClass('inter-font-class')
    })

    it('renders children correctly', () => {
        const { getByText } = render(
            <RootLayout>
                <div>Test content</div>
            </RootLayout>
        )

        expect(getByText('Test content')).toBeInTheDocument()
    })

    it('has correct document structure', () => {
        const { container } = render(
            <RootLayout>
                <div data-testid="child-content">Child content</div>
            </RootLayout>
        )

        const htmlElement = container.querySelector('html')
        const bodyElement = container.querySelector('body')
        const childContent = container.querySelector('[data-testid="child-content"]')

        expect(htmlElement).toContainElement(bodyElement)
        expect(bodyElement).toContainElement(childContent)
    })

    it('applies Inter font configuration', () => {
        // Test that Inter font is imported and configured
        const { Inter } = require('next/font/google')
        expect(Inter).toHaveBeenCalledWith({ subsets: ['latin'] })
    })
})
