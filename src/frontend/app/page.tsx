import AppShell from '@/components/AppShell';
import Chat from '@/components/Chat';

export default function Home() {
    return (
        <AppShell fullWidth>
            <main className="flex-1 flex flex-col min-h-0">
                <Chat />
            </main>
        </AppShell>
    );
} 