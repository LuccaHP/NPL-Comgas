-- Schema para análises de chamadas RAG
-- Extensões necessárias para UUID e busca textual
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- Tabela principal para armazenar análises completas das chamadas
-- Substituirá o mock Pinecone para persistência real
CREATE TABLE IF NOT EXISTS call_analysis (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    chamada_id INTEGER, -- Referência opcional para tabela chamadas existente
    
    -- Metadados extraídos do arquivo
    filename VARCHAR(255),
    duration_seconds INTEGER,
    upload_timestamp TIMESTAMP DEFAULT NOW(),
    
    -- Resultados Watson STT
    transcript_full TEXT,
    speaker_count INTEGER,
    watson_confidence DECIMAL(5,4),
    
    -- Resultados OpenAI Speaker Mapping
    client_segments TEXT[], -- Array de segmentos do cliente
    agent_segments TEXT[],  -- Array de segmentos do atendente
    openai_confidence DECIMAL(5,4),
    
    -- Resultados QA Engine (100+ critérios)
    total_criteria_count INTEGER,
    passed_criteria_count INTEGER,
    failed_criteria_count INTEGER,
    overall_score DECIMAL(3,2), -- Score 0.00 to 1.00
    criteria_results JSONB,     -- Detalhes completos dos critérios
    
    -- Campos RAG para busca semântica futura
    searchable_content TEXT,    -- Texto otimizado para busca
    -- content_vector VECTOR(1536), -- Para embedding futuro (pgvector)
    
    -- Timestamps de controle
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);

-- Índices otimizados para consultas RAG
CREATE INDEX IF NOT EXISTS idx_call_analysis_chamada 
    ON call_analysis(chamada_id);

CREATE INDEX IF NOT EXISTS idx_call_analysis_score 
    ON call_analysis(overall_score);

CREATE INDEX IF NOT EXISTS idx_call_analysis_created 
    ON call_analysis(created_at DESC);

-- Índice para busca textual em português
CREATE INDEX IF NOT EXISTS idx_call_analysis_content_search 
    ON call_analysis USING gin(to_tsvector('portuguese', searchable_content));

-- Índice para busca por filename (consultas de debug)
CREATE INDEX IF NOT EXISTS idx_call_analysis_filename 
    ON call_analysis(filename);

-- Trigger para atualizar updated_at automaticamente
CREATE OR REPLACE FUNCTION update_call_analysis_updated_at()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = NOW();
    RETURN NEW;
END;
$$ language 'plpgsql';

CREATE TRIGGER trigger_call_analysis_updated_at 
    BEFORE UPDATE ON call_analysis 
    FOR EACH ROW 
    EXECUTE FUNCTION update_call_analysis_updated_at();

-- Comentários para documentação
COMMENT ON TABLE call_analysis IS 'Armazena análises completas de chamadas para sistema RAG';
COMMENT ON COLUMN call_analysis.searchable_content IS 'Conteúdo otimizado para busca textual (transcript + segments)';
COMMENT ON COLUMN call_analysis.criteria_results IS 'JSON com resultados detalhados dos 100+ critérios QA';
COMMENT ON COLUMN call_analysis.overall_score IS 'Score geral da chamada (0.00 = 0%, 1.00 = 100%)';