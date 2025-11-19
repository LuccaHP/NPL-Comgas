'use client';

import { useEffect, useMemo, useState } from 'react';
import Sidebar from './Sidebar';
import { Menu, Sun, Moon } from 'lucide-react';
import clsx from 'clsx';
import Aurora from './Aurora';

interface AppShellProps {
    children: React.ReactNode;
    fullWidth?: boolean;
}

export default function AppShell({ children, fullWidth }: AppShellProps) {
    const [isSidebarOpen, setIsSidebarOpen] = useState(false);
    const [isSidebarCollapsed, setIsSidebarCollapsed] = useState(false);
    const [width, setWidth] = useState<number>(typeof window !== 'undefined' ? window.innerWidth : 1024);
    const [theme, setTheme] = useState<'light' | 'dark'>('light');
    const [mounted, setMounted] = useState(false);

    // Initialize theme from localStorage after mount to avoid hydration mismatch
    useEffect(() => {
        setMounted(true);
        const stored = window.localStorage.getItem('theme');
        if (stored === 'light' || stored === 'dark') {
            setTheme(stored);
        } else {
            const attr = document.documentElement.getAttribute('data-theme') as 'light' | 'dark' | null;
            if (attr) setTheme(attr);
        }
    }, []);

    useEffect(() => { const onResize = () => setWidth(window.innerWidth); window.addEventListener('resize', onResize); return () => window.removeEventListener('resize', onResize); }, []);
    useEffect(() => {
        if (!mounted) return;
        document.documentElement.setAttribute('data-theme', theme);
        try { window.localStorage.setItem('theme', theme); } catch {}
    }, [theme, mounted]);

    const isMobile = useMemo(() => width < 1024, [width]);

    const lightStops = ['#CFEFFF', '#DFFBEF', '#E4F4FF']; // tons claros azul/verde Comgás
    const darkStops = ['#007CBA', '#01C55F', '#00AEEF'];

    return (
        <div className="h-screen w-screen flex app-bg overflow-hidden" style={{ color: 'rgb(var(--color-text))' }}>
            <Sidebar
                isOpen={isMobile ? isSidebarOpen : true}
                isMobile={isMobile}
                onClose={() => setIsSidebarOpen(false)}
                onToggleCollapse={() => setIsSidebarCollapsed(prev => !prev)}
                isCollapsed={isSidebarCollapsed}
            />

            <div className="flex-1 flex flex-col min-w-0" style={{ backgroundColor: 'transparent' }}>
                <div className="h-14 flex items-center px-3 border-b border-black/10" style={{ backgroundColor: 'rgb(var(--surface-1))' }}>
                    <button className="p-2 rounded-md hover:bg-black/5 lg:hidden" onClick={() => setIsSidebarOpen(true)} title="Abrir menu">
                        <Menu className="w-5 h-5" />
                    </button>
                    <div className={clsx('mx-auto text-sm', 'lg:mx-0 lg:ml-2')} style={{ color: 'rgb(var(--color-muted))' }}>
                        ChatBot Assistant — Comgás
                    </div>
                    <button onClick={() => setTheme(prev => (prev === 'dark' ? 'light' : 'dark'))} className="ml-auto p-2 rounded-md hover:bg-black/5" title="Alternar tema">
                        {theme === 'dark' ? <Sun className="w-5 h-5" /> : <Moon className="w-5 h-5" />}
                    </button>
                </div>

                <div className="relative flex-1 flex flex-col overflow-hidden" style={{ backgroundColor: 'transparent' }}>
                    <Aurora
                        colorStops={theme === 'dark' ? darkStops : lightStops}
                        blend={theme === 'dark' ? 0.7 : 0.4}
                        amplitude={theme === 'dark' ? 1.1 : 0.9}
                        speed={0.7}
                    />
                    <div className={clsx('w-full flex-1 flex flex-col min-h-0', fullWidth ? 'px-2 lg:px-4' : 'max-w-5xl mx-auto px-2 lg:px-4')} style={{ backgroundColor: 'transparent' }}>
                        {children}
                    </div>
                </div>
            </div>
        </div>
    );
} 