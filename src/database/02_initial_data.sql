-- Inserir alguns clientes
INSERT INTO clientes(id) VALUES (gen_random_uuid()), (gen_random_uuid());

-- Inserir alguns atendentes
INSERT INTO atendentes(id) VALUES (gen_random_uuid()), (gen_random_uuid());

-- Inserir chamadas de exemplo
-- Pegando o primeiro cliente e atendente criados
WITH c AS (SELECT id FROM clientes LIMIT 1),
     a AS (SELECT id FROM atendentes LIMIT 1)
INSERT INTO chamadas (cliente_id, atendente_id, date_ts)
SELECT c.id, a.id, NOW() - interval '1 day' FROM c, a;

WITH c AS (SELECT id FROM clientes OFFSET 1 LIMIT 1),
     a AS (SELECT id FROM atendentes OFFSET 1 LIMIT 1)
INSERT INTO chamadas (cliente_id, atendente_id, date_ts)
SELECT c.id, a.id, NOW() FROM c, a;

-- Inserir segmentos para a primeira chamada
WITH ch AS (SELECT id FROM chamadas ORDER BY date_ts LIMIT 1)
INSERT INTO segmentos (chamada_id, segment, atendente, start_time, end_time, delta_pitch)
SELECT ch.id, 'Bom dia, em que posso ajudar?', TRUE, 0.0, 2.4, 0.05 FROM ch
UNION ALL
SELECT ch.id, 'Minha conta veio com valor acima do normal.', FALSE, 2.5, 6.8, -0.02 FROM ch;

-- Inserir segmentos para a segunda chamada
WITH ch AS (SELECT id FROM chamadas ORDER BY date_ts DESC LIMIT 1)
INSERT INTO segmentos (chamada_id, segment, atendente, start_time, end_time, delta_pitch)
SELECT ch.id, 'Olá, estou verificando seu histórico...', TRUE, 0.0, 3.0, 0.01 FROM ch
UNION ALL
SELECT ch.id, 'Obrigado, aguardo a análise.', FALSE, 3.2, 5.6, -0.03 FROM ch;
