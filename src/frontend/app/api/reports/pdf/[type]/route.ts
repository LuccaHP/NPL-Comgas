import { NextRequest, NextResponse } from 'next/server';

const LLM_BASE_URL = process.env.LLM_BASE_URL || 'http://llm_service:8100';

export async function GET(request: NextRequest, context: any) {
    const { type } = context?.params ?? {};
    const url = new URL(request.url);

    let targetUrl: string | null = null;

    if (type === 'general') {
        targetUrl = `${LLM_BASE_URL}/api/tools/pdf/general/download`;
    } else if (type === 'individual') {
        const callId = url.searchParams.get('callId');
        if (!callId) {
            return NextResponse.json({ error: 'callId é obrigatório para relatórios individuais' }, { status: 400 });
        }
        targetUrl = `${LLM_BASE_URL}/api/tools/pdf/individual/download/${encodeURIComponent(callId)}`;
    } else {
        return NextResponse.json({ error: 'Tipo de relatório inválido' }, { status: 404 });
    }

    try {
        const response = await fetch(targetUrl, {
            method: 'GET',
            headers: {
                'Accept': 'application/pdf'
            },
            cache: 'no-store'
        });

        if (!response.ok) {
            const errorBody = await response.text();
            return NextResponse.json(
                { error: `Falha ao baixar PDF (${response.status})`, detail: errorBody },
                { status: response.status }
            );
        }

        const buffer = Buffer.from(await response.arrayBuffer());
        const headers = new Headers(response.headers);
        headers.set('Content-Type', 'application/pdf');
        headers.set('Cache-Control', 'no-store');

        return new NextResponse(buffer, {
            status: 200,
            headers
        });
    } catch (error) {
        return NextResponse.json(
            { error: 'Falha ao comunicar com o serviço de relatórios', detail: error instanceof Error ? error.message : String(error) },
            { status: 500 }
        );
    }
}
