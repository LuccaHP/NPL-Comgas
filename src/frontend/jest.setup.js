import '@testing-library/jest-dom'

// Mock Next.js router
jest.mock('next/navigation', () => ({
  useRouter() {
    return {
      push: jest.fn(),
      replace: jest.fn(),
      back: jest.fn(),
      prefetch: jest.fn(),
    }
  },
  useSearchParams() {
    return new URLSearchParams()
  },
  usePathname() {
    return '/'
  },
}))

// Mock fetch globally
global.fetch = jest.fn()

// Mock CSS custom properties
Object.defineProperty(window, 'getComputedStyle', {
  value: () => ({
    getPropertyValue: (prop) => {
      if (prop === '--brand-primary') return '0, 124, 186'
      if (prop === '--surface-1') return '255, 255, 255'
      if (prop === '--surface-2') return '248, 250, 252'
      if (prop === '--color-text') return '15, 23, 42'
      if (prop === '--color-muted') return '100, 116, 139'
      return ''
    }
  }),
})

// Suppress act warnings in tests - these are expected in our test scenarios
const originalError = console.error
beforeAll(() => {
  console.error = (...args) => {
    if (
      typeof args[0] === 'string' &&
      args[0].includes('Warning: An update to') &&
      args[0].includes('inside a test was not wrapped in act')
    ) {
      return
    }
    originalError.call(console, ...args)
  }
})

afterAll(() => {
  console.error = originalError
})

// Mock TextEncoder/TextDecoder for jsPDF compatibility
global.TextEncoder = global.TextEncoder || class {
  encode() { return new Uint8Array() }
}

global.TextDecoder = global.TextDecoder || class {
  decode() { return '' }
}

// Mock scrollIntoView for all elements
Element.prototype.scrollIntoView = jest.fn()
