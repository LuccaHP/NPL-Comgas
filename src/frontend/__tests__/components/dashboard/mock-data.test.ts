import mockData from '../../../components/dashboard/mock-data'
import { DashboardStats } from '../../../components/dashboard/DashboardView'

describe('Mock Data', () => {
    it('exports valid dashboard stats object', () => {
        expect(mockData).toBeDefined()
        expect(typeof mockData).toBe('object')
    })

    it('has correct data structure', () => {
        expect(mockData).toHaveProperty('totalCalls')
        expect(mockData).toHaveProperty('averageScore')
        expect(mockData).toHaveProperty('averageDurationSec')
        expect(mockData).toHaveProperty('mostRepeatedWords')
        expect(mockData).toHaveProperty('sentimentOverTime')
        expect(mockData).toHaveProperty('callsPerDay')
    })

    it('has valid totalCalls value', () => {
        expect(typeof mockData.totalCalls).toBe('number')
        expect(mockData.totalCalls).toBeGreaterThan(0)
        expect(mockData.totalCalls).toBe(1243)
    })

    it('has valid averageScore value', () => {
        expect(typeof mockData.averageScore).toBe('number')
        expect(mockData.averageScore).toBeGreaterThanOrEqual(0)
        expect(mockData.averageScore).toBeLessThanOrEqual(100)
        expect(mockData.averageScore).toBe(76.4)
    })

    it('has valid averageDurationSec value', () => {
        expect(typeof mockData.averageDurationSec).toBe('number')
        expect(mockData.averageDurationSec).toBeGreaterThan(0)
        expect(mockData.averageDurationSec).toBe(332) // 5 * 60 + 32
    })

    it('has valid mostRepeatedWords array', () => {
        expect(Array.isArray(mockData.mostRepeatedWords)).toBe(true)
        expect(mockData.mostRepeatedWords.length).toBeGreaterThan(0)
        expect(mockData.mostRepeatedWords.length).toBeLessThanOrEqual(20)

        // Check structure of word objects
        mockData.mostRepeatedWords.forEach(wordObj => {
            expect(wordObj).toHaveProperty('word')
            expect(wordObj).toHaveProperty('count')
            expect(typeof wordObj.word).toBe('string')
            expect(typeof wordObj.count).toBe('number')
            expect(wordObj.count).toBeGreaterThan(0)
        })
    })

    it('has words sorted by count in descending order', () => {
        const words = mockData.mostRepeatedWords
        for (let i = 0; i < words.length - 1; i++) {
            expect(words[i].count).toBeGreaterThanOrEqual(words[i + 1].count)
        }
    })

    it('has valid sentimentOverTime array', () => {
        expect(Array.isArray(mockData.sentimentOverTime)).toBe(true)
        expect(mockData.sentimentOverTime.length).toBe(14)

        mockData.sentimentOverTime.forEach(item => {
            expect(item).toHaveProperty('date')
            expect(item).toHaveProperty('score')
            expect(typeof item.date).toBe('string')
            expect(typeof item.score).toBe('number')
            expect(item.score).toBeGreaterThanOrEqual(0)
            expect(item.score).toBeLessThanOrEqual(100)

            // Check date format (YYYY-MM-DD)
            expect(item.date).toMatch(/^\d{4}-\d{2}-\d{2}$/)
        })
    })

    it('has valid callsPerDay array', () => {
        expect(Array.isArray(mockData.callsPerDay)).toBe(true)
        expect(mockData.callsPerDay.length).toBe(14)

        mockData.callsPerDay.forEach(item => {
            expect(item).toHaveProperty('date')
            expect(item).toHaveProperty('count')
            expect(typeof item.date).toBe('string')
            expect(typeof item.count).toBe('number')
            expect(item.count).toBeGreaterThan(0)

            // Check date format (YYYY-MM-DD)
            expect(item.date).toMatch(/^\d{4}-\d{2}-\d{2}$/)
        })
    })

    it('has dates in chronological order', () => {
        const sentimentDates = mockData.sentimentOverTime.map(item => new Date(item.date))
        const callsDates = mockData.callsPerDay.map(item => new Date(item.date))

        // Check sentiment dates are in order
        for (let i = 0; i < sentimentDates.length - 1; i++) {
            expect(sentimentDates[i].getTime()).toBeLessThanOrEqual(sentimentDates[i + 1].getTime())
        }

        // Check calls dates are in order
        for (let i = 0; i < callsDates.length - 1; i++) {
            expect(callsDates[i].getTime()).toBeLessThanOrEqual(callsDates[i + 1].getTime())
        }
    })

    it('has consistent date ranges', () => {
        const sentimentDates = mockData.sentimentOverTime.map(item => item.date)
        const callsDates = mockData.callsPerDay.map(item => item.date)

        expect(sentimentDates).toEqual(callsDates)
    })

    it('contains expected words', () => {
        const words = mockData.mostRepeatedWords.map(item => item.word)

        expect(words).toContain('atendimento')
        expect(words).toContain('conta')
        expect(words).toContain('gás')
        expect(words).toContain('vazamento')
    })

    it('has realistic data ranges', () => {
        // Check sentiment scores are in reasonable range
        mockData.sentimentOverTime.forEach(item => {
            expect(item.score).toBeGreaterThanOrEqual(60)
            expect(item.score).toBeLessThanOrEqual(90)
        })

        // Check call counts are in reasonable range
        mockData.callsPerDay.forEach(item => {
            expect(item.count).toBeGreaterThanOrEqual(40)
            expect(item.count).toBeLessThanOrEqual(65)
        })
    })

    it('conforms to DashboardStats type', () => {
        // This test ensures the mock data structure matches the expected type
        const data: DashboardStats = mockData
        expect(data).toBeDefined()
    })
})
