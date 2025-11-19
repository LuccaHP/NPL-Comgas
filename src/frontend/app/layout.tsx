import type { Metadata } from 'next'
import { Inter } from 'next/font/google'
import './globals.css'

const inter = Inter({ subsets: ['latin'] })

export const metadata: Metadata = {
    title: 'ChatBot UI',
    description: 'Interface de chatbot moderna e responsiva',
}

export default function RootLayout({
    children,
}: {
    children: React.ReactNode
}) {
    return (
        <html lang="pt-BR" suppressHydrationWarning>
            <head>
                <script dangerouslySetInnerHTML={{ __html: `
                    (function() {
                        try {
                            var stored = localStorage.getItem('theme');
                            var theme = stored === 'dark' ? 'dark' : (stored === 'light' ? 'light' : 'light');
                            document.documentElement.setAttribute('data-theme', theme);
                        } catch (e) {
                            document.documentElement.setAttribute('data-theme', 'light');
                        }
                    })();
                `}} />
            </head>
            <body className={inter.className}>{children}</body>
        </html>
    )
} 