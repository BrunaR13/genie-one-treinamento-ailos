-- =============================================================================
-- Consultas de referência (gabarito) das 4 missões
-- Também servem como "SQL de exemplo" e benchmarks no Genie Agent.
-- =============================================================================
USE treinamento.genie_one_ficticio;

-- Demo · cooperados ativos hoje por cooperativa (esperado: total 10.424)
SELECT c.nome_cooperativa, COUNT(*) AS cooperados_ativos
FROM cooperados p JOIN cooperativas c USING (id_cooperativa)
WHERE p.data_desligamento IS NULL
GROUP BY c.nome_cooperativa
ORDER BY cooperados_ativos DESC;

-- Missão 1 · admitidos na Vale Verde de 01/08 a 31/12/2026, por mês (esperado: 218)
SELECT date_trunc('MONTH', p.data_admissao) AS mes, COUNT(*) AS admitidos
FROM cooperados p JOIN cooperativas c USING (id_cooperativa)
WHERE c.nome_cooperativa = 'Cooperativa Vale Verde'
  AND p.data_admissao BETWEEN DATE'2026-08-01' AND DATE'2026-12-31'
GROUP BY ALL
ORDER BY mes;

-- Missão 2 · % de inadimplentes (atraso > 90 dias) no último fechamento
-- esperado (30/11/2026): 146 inadimplentes · 1,40% dos ativos · 4,04% dos tomadores
WITH ref AS (SELECT MAX(data_referencia) AS d FROM posicao_credito_mensal),
pos AS (
  SELECT id_cooperado, MAX(dias_atraso) AS max_atraso
  FROM posicao_credito_mensal WHERE data_referencia = (SELECT d FROM ref)
  GROUP BY id_cooperado
),
ativos AS (
  SELECT COUNT(*) AS n FROM cooperados
  WHERE data_admissao <= (SELECT d FROM ref)
    AND (data_desligamento IS NULL OR data_desligamento > (SELECT d FROM ref))
)
SELECT (SELECT d FROM ref)                                        AS data_referencia,
       COUNT_IF(max_atraso > 90)                                  AS inadimplentes,
       ROUND(100 * COUNT_IF(max_atraso > 90) / (SELECT n FROM ativos), 2) AS pct_sobre_ativos,
       ROUND(100 * COUNT_IF(max_atraso > 90) / COUNT(*), 2)       AS pct_sobre_tomadores
FROM pos;

-- Missão 2 (variação) · % do saldo com atraso > 90 dias (esperado: 2,99%)
SELECT ROUND(100 * SUM(CASE WHEN dias_atraso > 90 THEN saldo_devedor END) / SUM(saldo_devedor), 2) AS pct_saldo_inadimplente
FROM posicao_credito_mensal
WHERE data_referencia = (SELECT MAX(data_referencia) FROM posicao_credito_mensal);

-- Missão 3 · admitidos nos últimos 90 dias (até a última data com dados) com cartão ativo
-- esperado: 383 admitidos · 162 com cartão ativo · 42,3%
WITH limite AS (SELECT MAX(data_admissao) AS d FROM cooperados),
novos AS (
  SELECT id_cooperado FROM cooperados
  WHERE data_admissao > date_sub((SELECT d FROM limite), 90)
    AND data_admissao <= (SELECT d FROM limite)
)
SELECT COUNT(*)                                     AS admitidos_90d,
       COUNT_IF(tem_cartao_ativo)                   AS com_cartao_ativo,
       ROUND(100 * COUNT_IF(tem_cartao_ativo) / COUNT(*), 1) AS pct
FROM (
  SELECT n.id_cooperado,
         EXISTS (SELECT 1 FROM cartoes k WHERE k.id_cooperado = n.id_cooperado AND k.situacao_cartao = 'Ativo') AS tem_cartao_ativo
  FROM novos n
);

-- Missão 4 · cooperados ativos no fim de cada mês de 2026 (esperado: 9.422 → 10.424)
WITH meses AS (
  SELECT LEAST(last_day(m), DATE'2026-12-28') AS fim_mes
  FROM (SELECT explode(sequence(DATE'2026-01-01', DATE'2026-12-01', INTERVAL 1 MONTH)) AS m)
)
SELECT m.fim_mes,
       COUNT(p.id_cooperado) AS cooperados_ativos
FROM meses m
LEFT JOIN cooperados p
  ON p.data_admissao <= m.fim_mes
 AND (p.data_desligamento IS NULL OR p.data_desligamento > m.fim_mes)
GROUP BY m.fim_mes
ORDER BY m.fim_mes;
