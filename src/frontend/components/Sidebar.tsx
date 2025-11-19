'use client';

import { useEffect, useMemo, useState } from 'react';
import { Plus, MessageSquare, Search, Home, ChevronLeft, ChevronRight, BarChart3 } from 'lucide-react';
import clsx from 'clsx';
import Link from 'next/link';
import { usePathname, useRouter } from 'next/navigation';

interface SidebarProps {
    isOpen: boolean;
    isMobile: boolean;
    onClose: () => void;
    onToggleCollapse: () => void;
    isCollapsed: boolean;
}

export default function Sidebar({ isOpen, isMobile, onClose, onToggleCollapse, isCollapsed }: SidebarProps) {
    const [mounted, setMounted] = useState(false);
    const [query, setQuery] = useState('');
    const [history, setHistory] = useState<Array<{ id: string; title: string; updatedAt: number }>>([]);
    const pathname = usePathname();
    const router = useRouter();

    useEffect(() => { setMounted(true); }, []);

    useEffect(() => {
        try {
            const raw = window.localStorage.getItem('chat_history');
            const parsed = raw ? JSON.parse(raw) as Array<{ id: string; title?: string; updatedAt?: number }> : [];
            const normalized = parsed.map((c, i) => ({ id: c.id || `conv_${i}`, title: c.title || `Conversa ${i + 1}`, updatedAt: c.updatedAt || Date.now() })).sort((a, b) => b.updatedAt - a.updatedAt);
            setHistory(normalized);
        } catch {
            setHistory([]);
        }
    }, [mounted]);

    const filtered = useMemo(() => {
        const q = query.trim().toLowerCase();
        if (!q) return history;
        return history.filter(item => item.title.toLowerCase().includes(q) || item.id.toLowerCase().includes(q));
    }, [history, query]);

    const sidebarWidth = isCollapsed ? 72 : 260; // px

    return (
        <>
            {mounted && isMobile && (
                <div
                    onClick={onClose}
                    className={clsx('fixed inset-0 bg-black/40 transition-opacity z-40', isOpen ? 'opacity-100' : 'opacity-0 pointer-events-none')}
                />
            )}

            <aside
                className={clsx(
                    'h-full text-gray-200 flex flex-col border-r z-50 flex-shrink-0',
                    'transition-all duration-300 ease-in-out',
                    isMobile ? clsx('fixed top-0 left-0', isOpen ? 'translate-x-0' : '-translate-x-full') : 'relative translate-x-0'
                )}
                style={{ width: isMobile ? 280 : sidebarWidth, backgroundColor: 'rgb(var(--surface-1))', borderColor: 'rgba(0,0,0,.08)' }}
            >
                <div className="p-3" style={{ borderBottom: '1px solid rgba(0,0,0,.08)' }}>
                    <button
                        className="w-full flex items-center justify-center gap-2 px-3 py-2 rounded-md text-sm hover:opacity-80 transition-opacity"
                        style={{ backgroundColor: 'rgb(var(--surface-2))', color: 'rgb(var(--color-text))' }}
                        onClick={() => {
                            // Navigate to home page and clear any existing chat
                            router.push('/');
                            if (isMobile) onClose();
                        }}
                    >
                        <Plus className="w-4 h-4" />
                        {!isCollapsed && <span>Novo chat</span>}
                    </button>
                </div>

                {mounted && !isCollapsed && (
                    <div className="p-2" style={{ borderBottom: '1px solid rgba(0,0,0,.08)' }}>
                        <div className="relative">
                            <input
                                type="text"
                                value={query}
                                placeholder="Buscar conversas..."
                                onChange={(e) => setQuery(e.target.value)}
                                className="w-full text-sm px-8 py-2 rounded-md outline-none"
                                style={{ backgroundColor: 'rgb(var(--surface-2))', color: 'rgb(var(--color-text))' }}
                            />
                            <Search className="w-4 h-4 absolute left-2 top-1/2 -translate-y-1/2" style={{ color: 'rgb(var(--color-muted))' }} />
                        </div>
                    </div>
                )}

                <nav className="flex-1 overflow-y-auto p-2 space-y-1">
                    <SidebarItem href="/" icon={<Home className="w-4 h-4" />} label="Início" collapsed={isCollapsed} active={pathname === '/'} />
                    <SidebarItem href="/dashboard" icon={<BarChart3 className="w-4 h-4" />} label="Dashboard" collapsed={isCollapsed} active={pathname?.startsWith('/dashboard') ?? false} />
                    {mounted && !isCollapsed && (
                        <div className="mt-2">
                            <div className="px-3 py-1 text-xs" style={{ color: 'rgb(var(--color-muted))' }}>Histórico</div>
                            <div className="space-y-1">
                                {filtered.length === 0 && (
                                    <div className="px-3 py-2 text-xs" style={{ color: 'rgb(var(--color-muted))' }}>Nenhuma conversa</div>
                                )}
                                {filtered.map(item => (
                                    <SidebarItem key={item.id} href={`/?chat=${encodeURIComponent(item.id)}`} icon={<MessageSquare className="w-4 h-4" />} label={item.title} collapsed={false} active={false} />
                                ))}
                            </div>
                        </div>
                    )}
                </nav>

                <div className="p-2" style={{ borderTop: '1px solid rgba(0,0,0,.08)' }}>
                    <button
                        onClick={onToggleCollapse}
                        className="w-full flex items-center justify-center gap-2 px-3 py-2 rounded-md"
                        style={{ backgroundColor: 'rgb(var(--surface-2))', color: 'rgb(var(--color-text))' }}
                        title={isCollapsed ? 'Expandir' : 'Retrair'}
                    >
                        {isCollapsed ? <ChevronRight className="w-4 h-4" /> : <ChevronLeft className="w-4 h-4" />}
                        {!isCollapsed && <span className="text-sm">{isCollapsed ? 'Expandir' : 'Retrair'}</span>}
                    </button>
                </div>
            </aside>
        </>
    );
}

function SidebarItem({ icon, label, collapsed, href, active }: { icon: React.ReactNode; label: string; collapsed: boolean; href?: string; active?: boolean }) {
    const inner = (
        <div
            className={clsx(
                'w-full flex items-center gap-3 px-3 py-2 rounded-md text-sm transition-colors',
                active ? 'bg-black/5' : 'hover:bg-black/5'
            )}
            style={{ color: 'rgb(var(--color-text))' }}
        >
            <span className="flex-shrink-0 w-5 h-5 grid place-items-center" style={{ color: 'rgb(var(--color-muted))' }}>{icon}</span>
            {!collapsed && <span className="truncate">{label}</span>}
        </div>
    );

    if (href) {
        return (
            <Link href={href} className="block">
                {inner}
            </Link>
        );
    }

    return (
        <button className="w-full text-left">
            {inner}
        </button>
    );
} 