-- =============================================================================
-- Treinamento 2 · GABARITO (uso do instrutor)
-- Números esperados com os dados fictícios --seed 42 (ver gabarito.md).
-- =============================================================================
USE treinamento.genie_one_ficticio;

-- =============================================================================
-- LAB 1 · Parte B · consultas progressivas
-- =============================================================================

-- 1. SELECT com filtros · admitidos de 01/08 a 31/12/2026 na Cooperativa Vale Verde (218 linhas)
SELECT p.id_cooperado, p.tipo_pessoa, p.data_admissao, p.data_desligamento
FROM cooperados p
JOIN cooperativas c ON c.id_cooperativa = p.id_cooperativa
WHERE c.nome_cooperativa = 'Cooperativa Vale Verde'
  AND p.data_admissao BETWEEN DATE'2026-08-01' AND DATE'2026-12-31'
ORDER BY p.data_admissao;

-- 2. GROUP BY · admissões por mês e por cooperativa em 2026 (60 linhas; total 1.653)
SELECT date_trunc('MONTH', p.data_admissao) AS mes,
       c.nome_cooperativa,
       COUNT(*) AS admissoes
FROM cooperados p
JOIN cooperativas c ON c.id_cooperativa = p.id_cooperativa
WHERE p.data_admissao >= DATE'2026-01-01'
GROUP BY ALL
ORDER BY mes, admissoes DESC;

-- 3. JOIN · admitidos nos últimos 90 dias com cartão ativo (383 admitidos · 162 com cartão · 42,3%)
--    Atenção: JOIN direto com cartoes duplica cooperados com 2 cartões. Use DISTINCT ou EXISTS.
WITH novos AS (
  SELECT id_cooperado
  FROM cooperados
  WHERE data_admissao > date_sub((SELECT MAX(data_admissao) FROM cooperados), 90)
)
SELECT COUNT(DISTINCT n.id_cooperado)                                            AS admitidos_90d,
       COUNT(DISTINCT CASE WHEN k.situacao_cartao = 'Ativo' THEN n.id_cooperado END) AS com_cartao_ativo,
       ROUND(100 * COUNT(DISTINCT CASE WHEN k.situacao_cartao = 'Ativo' THEN n.id_cooperado END)
                 / COUNT(DISTINCT n.id_cooperado), 1)                            AS pct
FROM novos n
LEFT JOIN cartoes k ON k.id_cooperado = n.id_cooperado;

-- 4. Percentuais · % de inadimplentes por cooperativa no último fechamento (sobre tomadores)
--    Campos Gerais 5,88% · Rio Claro 4,37% · Vale Verde 3,69% · Serra Azul 3,67% · Litoral Sul 3,20%
WITH ult AS (SELECT MAX(data_referencia) AS d FROM posicao_credito_mensal),
por_cooperado AS (
  SELECT id_cooperado, MAX(dias_atraso) AS max_atraso
  FROM posicao_credito_mensal
  WHERE data_referencia = (SELECT d FROM ult)
  GROUP BY id_cooperado
)
SELECT c.nome_cooperativa,
       COUNT(*)                                            AS tomadores,
       COUNT_IF(pc.max_atraso > 90)                        AS inadimplentes,
       ROUND(100 * COUNT_IF(pc.max_atraso > 90) / COUNT(*), 2) AS pct_inadimplencia
FROM por_cooperado pc
JOIN cooperados p    ON p.id_cooperado = pc.id_cooperado
JOIN cooperativas c  ON c.id_cooperativa = p.id_cooperativa
GROUP BY ALL
ORDER BY pct_inadimplencia DESC;

-- 5. Série temporal · cooperados ativos no fim de cada mês de 2026 (9.422 → 10.424)
WITH meses AS (
  SELECT LEAST(last_day(m), DATE'2026-12-28') AS fim_mes
  FROM (SELECT explode(sequence(DATE'2026-01-01', DATE'2026-12-01', INTERVAL 1 MONTH)) AS m)
)
SELECT m.fim_mes, COUNT(p.id_cooperado) AS cooperados_ativos
FROM meses m
LEFT JOIN cooperados p
  ON p.data_admissao <= m.fim_mes
 AND (p.data_desligamento IS NULL OR p.data_desligamento > m.fim_mes)
GROUP BY m.fim_mes
ORDER BY m.fim_mes;

-- =============================================================================
-- LAB 2 · AI Functions (sempre com LIMIT na turma)
-- =============================================================================

-- 1. Olhar os dados
SELECT * FROM atendimentos LIMIT 10;

-- 2. Classificar o motivo com ai_classify
SELECT id_atendimento, motivo_registrado, texto_atendimento,
       ai_classify(texto_atendimento,
                   '["Cartão","Crédito","Conta corrente","PIX","Atendimento"]',
                   map('version', '2.0')):response[0]::STRING AS motivo_ia
FROM atendimentos
LIMIT 20;

-- 3. Conferir: onde a IA discorda do atendente? (tabela já classificada pelo instrutor, 400 linhas)
SELECT motivo_registrado, motivo_ia, COUNT(*) AS qtd
FROM atendimentos_classificados
GROUP BY ALL
ORDER BY motivo_registrado, qtd DESC;

-- 4. Extrair produto, valor e data com ai_extract
SELECT id_atendimento, texto_atendimento,
       ex:response:produto::STRING AS produto,
       ex:response:valor::DOUBLE   AS valor,
       ex:response:data::STRING    AS data_mencionada
FROM (
  SELECT *, ai_extract(texto_atendimento,
           '{"produto":{"type":"string"},"valor":{"type":"number"},"data":{"type":"string"}}',
           map('version', '2.0')) AS ex
  FROM atendimentos
  LIMIT 10
);

-- 5. (Extra) Combinar IA com dados estruturados: motivos por cooperativa
SELECT c.nome_cooperativa, a.motivo_ia, COUNT(*) AS qtd
FROM atendimentos_classificados a
JOIN cooperados p   ON p.id_cooperado = a.id_cooperado
JOIN cooperativas c ON c.id_cooperativa = p.id_cooperativa
GROUP BY ALL
ORDER BY c.nome_cooperativa, qtd DESC;

-- Plano B: se o warehouse não aceitar map('version','2.0'), use a assinatura clássica:
--   ai_classify(texto_atendimento, ARRAY('Cartão','Crédito','Conta corrente','PIX','Atendimento'))  -> STRING
--   ai_extract(texto_atendimento, ARRAY('produto','valor','data'))                                -> STRUCT

-- =============================================================================
-- LAB 3 · Parte A · Metric Views
-- =============================================================================

-- 1. Admissões Vale Verde ago-dez/2026 (= Lab 1 consulta 1: 218)
SELECT MEASURE(admissoes) AS admissoes
FROM mv_cooperados
WHERE cooperativa = 'Cooperativa Vale Verde'
  AND data_admissao BETWEEN DATE'2026-08-01' AND DATE'2026-12-31';

-- 2. Admissões por mês e cooperativa em 2026 (= Lab 1 consulta 2)
SELECT mes_admissao, cooperativa, MEASURE(admissoes) AS admissoes
FROM mv_cooperados
WHERE data_admissao >= DATE'2026-01-01'
GROUP BY ALL
ORDER BY ALL;

-- 3. Inadimplência por cooperativa no último fechamento (= Lab 1 consulta 4)
SELECT cooperativa,
       MEASURE(tomadores)        AS tomadores,
       MEASURE(inadimplentes)    AS inadimplentes,
       ROUND(100 * MEASURE(pct_inadimplencia), 2) AS pct_inadimplencia
FROM mv_credito
WHERE data_referencia = DATE'2026-11-30'
GROUP BY ALL
ORDER BY pct_inadimplencia DESC;

-- 4. PEGADINHA: saldo sem filtrar a data de referência
--    Sem filtro: R$ 437,75 mi (soma de 12 fechamentos) · Com filtro 30/11: R$ 44,75 mi
SELECT MEASURE(saldo_devedor) AS saldo_sem_filtro FROM mv_credito;
SELECT MEASURE(saldo_devedor) AS saldo_30_11 FROM mv_credito WHERE data_referencia = DATE'2026-11-30';

-- 5. Evolução mensal da inadimplência (alimenta o gráfico de linha)
SELECT data_referencia, ROUND(100 * MEASURE(pct_inadimplencia), 2) AS pct_inadimplencia
FROM mv_credito
GROUP BY ALL
ORDER BY data_referencia;

-- =============================================================================
-- LAB 4 · Divergências preparadas (SQL "gerado" para os participantes analisarem)
-- =============================================================================

-- D1 · "Qual o percentual de inadimplentes?" SEM filtro de data de referência
--      Resultado: 12,01% (501 / 4.170). Correto: 4,04% (146 / 3.615) em 30/11/2026.
--      Erro: considera quem atrasou em QUALQUER um dos 12 fechamentos.
SELECT COUNT(DISTINCT CASE WHEN dias_atraso > 90 THEN id_cooperado END) AS inadimplentes,
       COUNT(DISTINCT id_cooperado)                                     AS tomadores,
       ROUND(100 * COUNT(DISTINCT CASE WHEN dias_atraso > 90 THEN id_cooperado END)
                 / COUNT(DISTINCT id_cooperado), 2)                     AS pct
FROM posicao_credito_mensal;

-- D2 · Mesmo cálculo contando CONTRATOS em vez de cooperados (no último fechamento)
--      Resultado: 3,40% (147 / 4.324 contratos). A pergunta era sobre cooperados.
SELECT COUNT_IF(dias_atraso > 90) AS contratos_inadimplentes, COUNT(*) AS contratos,
       ROUND(100 * COUNT_IF(dias_atraso > 90) / COUNT(*), 2) AS pct
FROM posicao_credito_mensal
WHERE data_referencia = (SELECT MAX(data_referencia) FROM posicao_credito_mensal);

-- D3 · "Quantos cooperados ativos têm cartão ativo?" com duplicidade por JOIN
--      Resultado: 6.279 (conta CARTÕES). Correto: 5.489 cooperados (COUNT DISTINCT).
SELECT COUNT(*) AS cooperados_com_cartao_ativo
FROM cooperados p
JOIN cartoes k ON k.id_cooperado = p.id_cooperado
WHERE p.data_desligamento IS NULL
  AND k.situacao_cartao = 'Ativo';

-- D3 corrigida
SELECT COUNT(DISTINCT p.id_cooperado) AS cooperados_com_cartao_ativo
FROM cooperados p
JOIN cartoes k ON k.id_cooperado = p.id_cooperado
WHERE p.data_desligamento IS NULL
  AND k.situacao_cartao = 'Ativo';

-- =============================================================================
-- TOUR · consulta do alerta de demonstração (criação só pelo instrutor)
-- Condição sugerida: pct_inadimplencia > 4 → dispara com os dados atuais (4,04%)
-- =============================================================================
WITH por_cooperado AS (
  SELECT id_cooperado, MAX(dias_atraso) AS max_atraso
  FROM posicao_credito_mensal
  WHERE data_referencia = (SELECT MAX(data_referencia) FROM posicao_credito_mensal)
  GROUP BY id_cooperado
)
SELECT ROUND(100 * COUNT_IF(max_atraso > 90) / COUNT(*), 2) AS pct_inadimplencia
FROM por_cooperado;
