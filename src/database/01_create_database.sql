CREATE EXTENSION IF NOT EXISTS pgcrypto;

-- ==== Tabelas de referência ====

CREATE TABLE clientes (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid()
);

CREATE TABLE atendentes (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid()
);

-- ==== Núcleo ====

CREATE TABLE chamadas (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  cliente_id   UUID NOT NULL REFERENCES clientes(id),
  atendente_id UUID NOT NULL REFERENCES atendentes(id),
  date_ts      TIMESTAMPTZ NOT NULL
);

CREATE TABLE segmentos (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  chamada_id  UUID NOT NULL REFERENCES chamadas(id) ON DELETE CASCADE,
  segment     TEXT NOT NULL,
  atendente   BOOLEAN NOT NULL,              -- true = fala do atendente
  start_time  DOUBLE PRECISION NOT NULL,     -- em segundos
  end_time    DOUBLE PRECISION NOT NULL,     -- em segundos
  delta_pitch DOUBLE PRECISION,             -- variacao de tom de voz  
  CONSTRAINT segmentos_tempo_chk
    CHECK (start_time >= 0 AND end_time >= start_time)
);

-- ==== Índices úteis ====

CREATE INDEX idx_chamadas_cliente_data 
  ON chamadas (cliente_id, date_ts DESC);

CREATE INDEX idx_chamadas_atendente_data 
  ON chamadas (atendente_id, date_ts DESC);

CREATE INDEX idx_segmentos_chamada_tempo 
  ON segmentos (chamada_id, start_time);
