'use client';

import { useEffect, useState } from 'react';
import AppShell from '@/components/AppShell';
import DashboardView from '@/components/dashboard/DashboardView';

interface DashboardData {
    totalCalls: number;
    averageScore: number;
    averageDurationSec: number;
    mostRepeatedWords: Array<{ word: string; count: number }>;
    sentimentOverTime: Array<{ date: string; score: number }>;
    callsPerDay: Array<{ date: string; count: number }>;
}

const emptyData: DashboardData = {
    totalCalls: 0,
    averageScore: 0,
    averageDurationSec: 0,
    mostRepeatedWords: [],
    sentimentOverTime: [],
    callsPerDay: [],
};

export default function DashboardPage() {
    const [data, setData] = useState<DashboardData>(emptyData);
    const [isLoading, setIsLoading] = useState(true);

    useEffect(() => {
        async function fetchDashboardData() {
            try {
                const response = await fetch('/api/dashboard', {
                    cache: 'no-store',
                });

                if (!response.ok) {
                    console.error('Failed to fetch dashboard data:', response.status);
                    setData(emptyData);
                    return;
                }

                const fetchedData = await response.json();
                setData(fetchedData);
            } catch (error) {
                console.error('Error fetching dashboard data:', error);
                setData(emptyData);
            } finally {
                setIsLoading(false);
            }
        }

        fetchDashboardData();
    }, []);

    return (
        <AppShell fullWidth>
            <main className="flex-1 flex flex-col min-h-0">
                <DashboardView data={data} isLoading={isLoading} />
            </main>
        </AppShell>
    );
} 