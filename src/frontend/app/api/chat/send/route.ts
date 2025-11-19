import { NextRequest, NextResponse } from 'next/server';
import { SendMessageResponse, AudioProcessingResult, QAAnalysisResult, RAGReportContent, RAGReportData } from '@/types/chat';
const NLP_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://nlp_service:8000';

// Função para processar áudio
async function processAudioFile(file: File): Promise<AudioProcessingResult> {
    console.log('Processando arquivo de áudio:', file.name, file.type, file.size);
    
    const formData = new FormData();
    formData.append('file', file);  // Mudado de 'audio' para 'file'

    try {
        const response = await fetch(`${NLP_BASE_URL}/api/v1/audio/process`, {
            method: 'POST',
            body: formData,
        });

        console.log('Response status:', response.status);
        console.log('Response headers:', Object.fromEntries(response.headers.entries()));

        if (!response.ok) {
            const errorText = await response.text();
            console.error('Error response body:', errorText);
            throw new Error(`Erro no processamento de áudio: ${response.status} - ${errorText}`);
        }

        const result = await response.json();
        console.log('Audio processing result:', result);
        return result;
    } catch (error) {
        console.error('Erro detalhado na função processAudioFile:', error);
        throw error;
    }
}

// Função para analisar QA
async function analyzeQA(audioResult: AudioProcessingResult): Promise<any> {
    console.log('Iniciando análise de QA...');
    
    // Formata o payload conforme a imagem
    const qaPayload = {
        id: audioResult.formatted_transcript.id,
        id_cliente: audioResult.formatted_transcript.id_cliente,
        id_atendente: audioResult.formatted_transcript.id_atendente,
        date: audioResult.formatted_transcript.date,
        transcript: audioResult.formatted_transcript.transcript,
        full_text: audioResult.formatted_transcript.full_text
    };

    try {
        const response = await fetch(`${NLP_BASE_URL}/api/qa/analisar`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify(qaPayload),
        });

        console.log('QA Analysis response status:', response.status);

        if (!response.ok) {
            const errorText = await response.text();
            console.error('QA Analysis error response body:', errorText);
            throw new Error(`Erro na análise de QA: ${response.status} - ${errorText}`);
        }

        const result = await response.json();
        console.log('QA Analysis result:', result);
        return result;
    } catch (error) {
        console.error('Erro detalhado na análise de QA:', error);
        throw error;
    }
}

// Função para verificar se é arquivo de áudio
function isAudioFile(fileType: string): boolean {
    return fileType.startsWith('audio/');
}

// LLM service settings
const LLM_BASE_URL = process.env.LLM_BASE_URL || 'http://llm_service:8100';

export async function POST(request: NextRequest) {
    try {
        // Simula processamento com delay
        await new Promise(resolve => setTimeout(resolve, 1000 + Math.random() * 2000));

        const formData = await request.formData();
        const text = formData.get('text') as string;
        const file = formData.get('file') as File | null;

        console.log('Received request - text:', text, 'file:', file?.name, file?.type);

        // Validação básica
        if (!text && !file) {
            return NextResponse.json(
                {
                    success: false,
                    error: 'Mensagem ou arquivo é obrigatório'
                } satisfies SendMessageResponse,
                { status: 400 }
            );
        }

        // Removido: simulação de erro aleatório

        // Gera resposta do bot baseada no contexto
    let botResponse = '';
    let audioProcessingResult: AudioProcessingResult | undefined = undefined;
    let qaAnalysisResult: any = undefined;
    let toolTrigger: string | undefined = undefined;
    let reportContent: RAGReportContent | undefined = undefined;

        if (file) {
            // Respostas específicas para arquivos
            const fileType = file.type;

            if (isAudioFile(fileType)) {
                try {
                    console.log('Detectado arquivo de áudio, iniciando processamento...');
                    
                    // Processa o áudio primeiro
                    audioProcessingResult = await processAudioFile(file);
                    console.log('Áudio processado, iniciando análise de QA...');
                    
                    // Depois faz a análise de QA
                    qaAnalysisResult = await analyzeQA(audioProcessingResult);
                    console.log('Análise de QA concluída');
                    
                    botResponse = `Áudio processado e analisado com sucesso! `;
                    
                } catch (error) {
                    console.error('Erro no processamento de áudio ou análise de QA:', error);
                    const errorMessage = error instanceof Error ? error.message : 'Erro desconhecido';
                    botResponse = `Erro ao processar o arquivo de áudio: ${errorMessage}`;
                }
            } else if (fileType.startsWith('image/')) {
                botResponse = `Recebi sua imagem "${file.name}". É uma bela imagem! Posso ajudá-lo a analisá-la ou tem alguma pergunta específica sobre ela?`;
            } else if (fileType === 'application/pdf') {
                botResponse = `Obrigado por enviar o PDF "${file.name}". Vou analisar o documento e posso ajudá-lo com dúvidas sobre o conteúdo.`;
            } else if (fileType.startsWith('text/')) {
                botResponse = `Recebi o arquivo de texto "${file.name}". Posso ajudá-lo a revisar ou analisar o conteúdo?`;
            } else {
                botResponse = `Recebi o arquivo "${file.name}". Como posso ajudá-lo com este documento?`;
            }
        } else {
            // Integra com o LLM service para resposta inteligente e tools RAG
            try {
                const llmRes = await fetch(`${LLM_BASE_URL}/api/chat`, {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ query: text, messages: [] })
                });
                if (!llmRes.ok) {
                    const errText = await llmRes.text();
                    throw new Error(`LLM error ${llmRes.status}: ${errText}`);
                }
                const llmJson = await llmRes.json() as { reply: string; tool_trigger?: string };
                const llmReply = (llmJson.reply || '').trim();
                botResponse = llmReply || 'Sem resposta.';
                toolTrigger = llmJson.tool_trigger;

                console.log('LLM response:', { reply: llmReply, tool_trigger: toolTrigger });

                // Handle dashboard stats query
                if (toolTrigger === 'dashboard_stats') {
                    try {
                        console.log('Executando consulta de estatísticas do dashboard...');

                        const toolRes = await fetch(`${LLM_BASE_URL}/api/tools/dashboard/stats`, {
                            method: 'POST',
                            headers: { 'Content-Type': 'application/json' },
                            body: JSON.stringify({ query: text, context: null })
                        });

                        if (!toolRes.ok) {
                            console.error('Erro ao consultar estatísticas:', toolRes.status);
                            botResponse = `${botResponse}\n\n❌ Erro ao consultar estatísticas. Tente novamente.`;
                        } else {
                            const toolData = await toolRes.json() as {
                                status: string;
                                message: string;
                                stats?: Record<string, any>;
                            };

                            if (toolData.status === 'ok' && toolData.message) {
                                // Replace bot response with formatted statistics
                                botResponse = toolData.message;
                            } else if (toolData.message) {
                                botResponse = `${botResponse}\n\n${toolData.message}`;
                            }
                        }
                    } catch (toolError) {
                        console.error('Erro ao consultar estatísticas:', toolError);
                        botResponse = `${botResponse}\n\n❌ Erro ao consultar estatísticas. Tente novamente.`;
                    }
                } else if (toolTrigger === 'pdf_individual' || toolTrigger === 'pdf_general') {
                    try {
                        const endpoint = toolTrigger === 'pdf_individual' ? 'individual' : 'general';
                        console.log(`Executando tool RAG: ${endpoint}`);

                        const toolRes = await fetch(`${LLM_BASE_URL}/api/tools/pdf/${endpoint}`, {
                            method: 'POST',
                            headers: { 'Content-Type': 'application/json' },
                            body: JSON.stringify({ query: text, context: null })
                        });

                        if (!toolRes.ok) {
                            console.error('Erro ao executar tool RAG:', toolRes.status);
                            botResponse = `${botResponse ? `${botResponse}\n\n` : ''}❌ Erro ao gerar relatório. Tente novamente.`;
                            return;
                        }

                        const toolData = await toolRes.json() as {
                            status: string;
                            message: string;
                            report_type?: string;
                            download_endpoint?: string;
                            metadata?: Record<string, any>;
                        };

                        if (toolData.status === 'ok') {
                            const reportType = (toolData.report_type ?? toolTrigger) as 'pdf_general' | 'pdf_individual';
                            const metadata = toolData.metadata ?? {};
                            let data: RAGReportData | undefined = undefined;

                            if (reportType === 'pdf_general') {
                                const stats = metadata.stats ?? {};
                                const distribution = stats.score_distribution ?? {};
                                data = {
                                    totalCalls: stats.total_calls ?? stats.totalCalls,
                                    avgScore: stats.avg_score ?? stats.average_score,
                                    avgDuration: stats.avg_duration_sec ?? stats.avg_duration,
                                    scoreDistribution: {
                                        high: distribution['80-100'] ?? distribution.high,
                                        medium: distribution['60-79'] ?? distribution.medium,
                                        low: distribution['0-59'] ?? distribution.low
                                    },
                                    scoreBuckets: {
                                        excellent: distribution.excellent,
                                        good: distribution.good,
                                        fair: distribution.fair,
                                        poor: distribution.poor
                                    }
                                };
                            } else if (reportType === 'pdf_individual') {
                                const qaSummary = metadata.qa_summary ?? {};
                                data = {
                                    callId: metadata.call_id ?? metadata.callId,
                                    filename: metadata.filename,
                                    individualScore: metadata.score,
                                    createdAt: metadata.created_at ?? metadata.createdAt,
                                    qaResults: {
                                        atendidos: qaSummary.atendidos,
                                        naoAtendidos: qaSummary.nao_atendidos,
                                        naoAplicaveis: qaSummary.nao_aplicaveis,
                                        total: qaSummary.total
                                    }
                                };
                            }

                            const callId = metadata.call_id ?? metadata.callId;
                            const downloadUrl = reportType === 'pdf_general'
                                ? '/api/reports/pdf/general'
                                : callId
                                    ? `/api/reports/pdf/individual?callId=${encodeURIComponent(callId)}`
                                    : undefined;

                            const summaryText = '';

                            reportContent = {
                                type: reportType,
                                title: reportType === 'pdf_general'
                                    ? 'Relatório Geral do Sistema'
                                    : metadata.filename
                                        ? `Relatório da Ligação ${metadata.filename}`
                                        : 'Relatório Individual da Ligação',
                                content: summaryText,
                                data,
                                downloadUrl,
                                generatedAt: metadata.generated_at,
                                filename: reportType === 'pdf_general'
                                    ? 'relatorio_geral.pdf'
                                    : metadata.filename ?? (callId ? `relatorio_${callId.slice(0, 8)}.pdf` : undefined)
                            };

                            toolTrigger = reportType;
                            botResponse = '';
                        } else {
                            const errorMessage = (toolData.message || '').trim();
                            botResponse = errorMessage
                                ? `${botResponse ? `${botResponse}\n\n` : ''}${errorMessage}`
                                : botResponse;
                        }
                    } catch (toolError) {
                        console.error('Erro ao executar tool RAG:', toolError);
                        botResponse = `${botResponse ? `${botResponse}\n\n` : ''}❌ Erro ao gerar relatório. Tente novamente.`;
                    }
                }
            } catch (e) {
                console.error('Erro ao chamar LLM service:', e);
                botResponse = 'Não consegui consultar o serviço de LLM agora. Tente novamente em instantes.';
            }
        }

        // Cria mensagem de resposta do bot
        const botMessage = {
            id: `bot_${Date.now()}_${Math.random().toString(36).substr(2, 9)}`,
            text: botResponse,
            sender: 'bot' as const,
            timestamp: new Date(),
            status: 'sent' as const,
            audioProcessingResult,
            qaAnalysisResult,
            toolTrigger,  // Incluir tool trigger na resposta
            reportContent
        };

        console.log('Retornando botMessage com qaAnalysisResult:', !!qaAnalysisResult);

        return NextResponse.json(
            {
                success: true,
                message: botMessage
            } satisfies SendMessageResponse
        );

    } catch (error) {
        console.error('Erro detalhado na API de chat:', error);
        
        // Log mais detalhado do erro
        if (error instanceof Error) {
            console.error('Error message:', error.message);
            console.error('Error stack:', error.stack);
        }

        return NextResponse.json(
            {
                success: false,
                error: `Erro interno do servidor: ${error instanceof Error ? error.message : 'Erro desconhecido'}`
            } satisfies SendMessageResponse,
            { status: 500 }
        );
    }
} 