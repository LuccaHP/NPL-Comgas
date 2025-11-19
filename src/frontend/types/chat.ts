export interface Message {
    id: string;
    text: string;
    sender: 'user' | 'bot';
    timestamp: Date | string;  // Pode ser Date (local) ou string (da API)
    status: 'sending' | 'sent' | 'error';
    file?: FileAttachment;
    audioProcessingResult?: AudioProcessingResult;
    qaAnalysisResult?: QAAnalysisResult;  // Novo campo para o resultado da análise de QA
    toolTrigger?: string;  // Tipo de tool acionado (pdf_general, pdf_individual)
    reportContent?: RAGReportContent;  // Conteúdo do relatório RAG gerado
}

export interface FileAttachment {
    name: string;
    size: number;
    type: string;
    url?: string;
}

export interface AudioProcessingResult {
    call_id: string;
    transcript_id: string;
    analysis_score: number;  // Mudado de string para number
    formatted_transcript: {
        id: string;
        id_cliente: string;
        id_atendente: string;
        date: string;
        transcript: Array<{
            segment: string;
            atendente: boolean;
            start_time: number;
            end_time: number;
            delta_pitch: number;
        }>;
        full_text: string;  // Movido para dentro de formatted_transcript
    };
}

export interface QAAnalysisResult {
    id: string;
    id_cliente: string;
    id_atendente: string;
    date: string;
    resultados: Array<{
        criterio_id: string;
        descricao: string;
        status: 'Atendido' | 'Não Atendido' | 'Não Aplicável';
        justificativa: string;
    }>;
    atendidos: number;
    nao_atendidos: number;
    nao_aplicaveis: number;
}

export const ALLOWED_FILE_TYPES = [
    'image/jpeg',
    'image/png',
    'image/gif',
    'application/pdf',
    'text/plain',
    'application/msword',
    'application/vnd.openxmlformats-officedocument.wordprocessingml.document',
    'audio/mpeg',
    'audio/wav',
    'audio/mp3',
    'audio/mp4',
    'audio/aac',
    'audio/ogg'
];

export const MAX_FILE_SIZE = 10 * 1024 * 1024; // 10MB

export interface ChatState {
    messages: Message[];
    isLoading: boolean;
    error: string | null;
}

export interface SendMessageRequest {
    text: string;
    file?: File;
}

export interface SendMessageResponse {
    success: boolean;
    message?: Message;
    error?: string;
}

// Tipos para integração RAG
export interface RAGReportContent {
    type: 'pdf_general' | 'pdf_individual';
    title: string;
    content: string;
    data?: RAGReportData;
    downloadUrl?: string;
    generatedAt?: string;
    filename?: string;
}

export interface RAGReportData {
    // Para relatório geral
    totalCalls?: number;
    avgScore?: number;
    avgDuration?: number;
    scoreDistribution?: {
        high?: number;
        medium?: number; 
        low?: number;
    };
    scoreBuckets?: {
        excellent?: number;
        good?: number;
        fair?: number;
        poor?: number;
    };
    
    // Para relatório individual
    callId?: string;
    filename?: string;
    individualScore?: number;
    createdAt?: string;
    qaResults?: {
        atendidos?: number;
        naoAtendidos?: number;
        naoAplicaveis?: number;
        total?: number;
    };
}

// Tipos para comunicação com LLM Service
export interface LLMChatRequest {
    messages: Array<{
        id: string;
        text: string;
        sender: 'user' | 'bot';
        timestamp?: string;
    }>;
    query: string;
}

export interface LLMChatResponse {
    reply: string;
    tool_trigger?: string;
}

export interface LLMToolRequest {
    query: string;
    context?: string;
}

export interface LLMToolResponse {
    status: 'ok' | 'error';
    message: string;
}
