/**
 * Dashboard Statistics API Route
 * Fetches real call analysis statistics from NLP service
 */

import { NextResponse } from 'next/server';

export interface DashboardStats {
    totalCalls: number;
    averageScore: number; // 0..100
    averageDurationSec: number;
    mostRepeatedWords: Array<{ word: string; count: number }>;
    sentimentOverTime: Array<{ date: string; score: number }>; // 0..100
    callsPerDay: Array<{ date: string; count: number }>;
}

export async function GET() {
    try {
        const nlpServiceUrl = process.env.NEXT_PUBLIC_API_URL || 'http://nlp_service:8000';
        
        console.log('[Dashboard API] Fetching from:', `${nlpServiceUrl}/api/v1/calls/stats`);
        
        // Fetch statistics from NLP service
        const response = await fetch(`${nlpServiceUrl}/api/v1/calls/stats`, {
            method: 'GET',
            headers: {
                'Content-Type': 'application/json',
            },
            cache: 'no-store', // Don't cache to get fresh data
        });

        if (!response.ok) {
            throw new Error(`NLP Service returned ${response.status}`);
        }

        const data = await response.json();
        const stats = data.statistics || {};

        console.log('[Dashboard API] Raw backend data:', {
            total_calls: stats.total_calls,
            average_score: stats.average_score,
            avg_duration: stats.average_duration_seconds,
            words_count: (stats.most_repeated_words || []).length,
            sentiment_count: (stats.sentiment_over_time || []).length,
            calls_per_day_count: (stats.calls_per_day || []).length
        });

        // Transform backend data to dashboard format
        // Backend now returns scores already normalized to 0-100
        const dashboardData: DashboardStats = {
            totalCalls: stats.total_calls || 0,
            averageScore: stats.average_score || 0,  // Already 0-100 from backend
            averageDurationSec: stats.average_duration_seconds || 0,
            mostRepeatedWords: stats.most_repeated_words || [],
            // Backend already returns sentiment_over_time as 0-100
            sentimentOverTime: (stats.sentiment_over_time || []).map((item: any) => ({
                date: item.date,
                score: Math.min(Math.max(item.score || 0, 0), 100) // Clamp to 0-100
            })),
            callsPerDay: stats.calls_per_day || [],
        };

        console.log('[Dashboard API] Transformed dashboard data:', {
            totalCalls: dashboardData.totalCalls,
            averageScore: dashboardData.averageScore.toFixed(2) + '%',
            avgDuration: dashboardData.averageDurationSec + 's',
            wordsCount: dashboardData.mostRepeatedWords.length,
            sentimentCount: dashboardData.sentimentOverTime.length,
            callsPerDayCount: dashboardData.callsPerDay.length
        });

        return NextResponse.json(dashboardData);
    } catch (error) {
        console.error('Error fetching dashboard stats:', error);
        
        // Return mock data as fallback
        const fallbackData: DashboardStats = {
            totalCalls: 0,
            averageScore: 0,
            averageDurationSec: 0,
            mostRepeatedWords: [],
            sentimentOverTime: [],
            callsPerDay: [],
        };
        
        return NextResponse.json(fallbackData, { 
            status: 200, // Return 200 with empty data instead of error
            headers: {
                'X-Fallback': 'true'
            }
        });
    }
}

