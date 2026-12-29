-- =============================================================================
-- Treinamento 3 (Avançado) · objetos de referência do instrutor
-- =============================================================================
-- Pré-requisitos: ambientes do T1 (../../ambiente/01_criar_tabelas.sql) e do T2
-- (../../treinamento-2-sql/ambiente/01_atendimentos_e_metric_views.sql).
-- Antes: envie ../../treinamento-2-sql/ambiente/dados/atendimentos_rotulados.csv
--        para /Volumes/treinamento/genie_one_ficticio/arquivos/
--
-- Cria (no schema de LEITURA dos participantes):
--   1. atendimentos_rotulados    → amostra rotulada para medir qualidade (Lab 4)
--   2. base_cooperados_ref        → versão de referência do que o Lab 5 (Designer) produz
--   3. mv_indicadores_ref         → gabarito da Metric View do Lab 3A
-- Os participantes criam as SUAS versões no sandbox (02_acessos_e_sandbox.sql).
-- Rode num SQL Warehouse Serverless.
-- =============================================================================
USE treinamento.genie_one_ficticio;

-- -----------------------------------------------------------------------------
-- 1. Amostra rotulada (60 atendimentos com o motivo correto)
-- -----------------------------------------------------------------------------
CREATE OR REPLACE TABLE atendimentos_rotulados (
  id_atendimento BIGINT NOT NULL COMMENT 'Atendimento da tabela atendimentos',
  motivo_correto STRING NOT NULL COMMENT 'Motivo correto, revisado manualmente (rótulo para medir qualidade)',
  CONSTRAINT pk_atend_rot PRIMARY KEY (id_atendimento),
  CONSTRAINT fk_atend_rot FOREIGN KEY (id_atendimento) REFERENCES atendimentos
) COMMENT 'Amostra rotulada (60 linhas) para medir a acurácia de AI Functions. Fictícia.';

INSERT INTO atendimentos_rotulados
SELECT * FROM read_files('/Volumes/treinamento/genie_one_ficticio/arquivos/atendimentos_rotulados.csv',
  format => 'csv', header => true, schema => 'id_atendimento BIGINT, motivo_correto STRING');

-- -----------------------------------------------------------------------------
-- 2. Base consolidada de cooperados (referência do Lab 5)
--    1 linha por cooperado · cadastro hoje + cartões hoje + crédito no último fechamento
-- -----------------------------------------------------------------------------
CREATE OR REPLACE TABLE base_cooperados_ref
COMMENT 'Base consolidada (1 linha por cooperado): cadastro e cartões na data atual; crédito no último fechamento mensal. Referência do Lab 5 (Lakeflow Designer). Fictícia.'
AS
WITH ult AS (
  SELECT MAX(data_referencia) AS d FROM posicao_credito_mensal
),
cred AS (
  SELECT id_cooperado,
         SUM(saldo_devedor) AS saldo_devedor,
         MAX(dias_atraso)   AS max_dias_atraso
  FROM posicao_credito_mensal
  WHERE data_referencia = (SELECT d FROM ult)
  GROUP BY id_cooperado
),
cart AS (
  SELECT id_cooperado,
         COUNT(*)                            AS qtd_cartoes,
         COUNT_IF(situacao_cartao = 'Ativo') AS qtd_cartoes_ativos
  FROM cartoes
  GROUP BY id_cooperado
)
SELECT p.id_cooperado,
       c.nome_cooperativa,
       po.nome_posto,
       p.tipo_pessoa,
       p.segmento,
       p.data_admissao,
       p.data_desligamento,
       p.data_desligamento IS NULL                AS ativo,
       COALESCE(ca.qtd_cartoes, 0)                AS qtd_cartoes,
       COALESCE(ca.qtd_cartoes_ativos, 0)         AS qtd_cartoes_ativos,
       COALESCE(ca.qtd_cartoes_ativos, 0) > 0     AS tem_cartao_ativo,
       cr.id_cooperado IS NOT NULL                AS tomador_credito,
       COALESCE(cr.max_dias_atraso, 0)            AS max_dias_atraso,
       COALESCE(cr.max_dias_atraso, 0) > 90       AS inadimplente,
       COALESCE(cr.saldo_devedor, 0)              AS saldo_devedor,
       (SELECT d FROM ult)                        AS data_referencia_credito
FROM cooperados p
JOIN cooperativas c             ON c.id_cooperativa = p.id_cooperativa
LEFT JOIN postos_atendimento po ON po.id_posto = p.id_posto
LEFT JOIN cart ca               ON ca.id_cooperado = p.id_cooperado
LEFT JOIN cred cr               ON cr.id_cooperado = p.id_cooperado;

-- Conferência: 12.000 linhas · 10.424 ativos · 5.489 ativos com cartão ativo · 3.615 tomadores · 146 inadimplentes
SELECT COUNT(*) AS linhas, COUNT_IF(ativo) AS ativos, COUNT_IF(ativo AND tem_cartao_ativo) AS ativos_cartao,
       COUNT_IF(tomador_credito) AS tomadores, COUNT_IF(inadimplente) AS inadimplentes
FROM base_cooperados_ref;

-- -----------------------------------------------------------------------------
-- 3. Metric View de referência (gabarito do Lab 3A)
--    Uma única fonte (1 linha por cooperado) → boa prática para Genie Agents
-- -----------------------------------------------------------------------------
CREATE OR REPLACE VIEW mv_indicadores_ref
WITH METRICS
LANGUAGE YAML
AS $$
  version: 1.1
  source: treinamento.genie_one_ficticio.base_cooperados_ref
  comment: "Indicadores de cooperados (fictícios): base ativa, admissões, cartão ativo e inadimplência. Cadastro e cartões = hoje; crédito = último fechamento (data_referencia_credito)."
  dimensions:
    - name: cooperativa
      expr: nome_cooperativa
    - name: posto_atendimento
      expr: nome_posto
    - name: tipo_pessoa
      expr: tipo_pessoa
    - name: segmento
      expr: segmento
    - name: data_admissao
      expr: data_admissao
    - name: mes_admissao
      expr: "DATE_TRUNC('MONTH', data_admissao)"
    - name: ativo
      expr: ativo
  measures:
    - name: cooperados_ativos
      expr: COUNT(1) FILTER (WHERE ativo)
      comment: "Cooperados sem data de desligamento"
    - name: admissoes
      expr: COUNT(1)
      comment: "Cooperados admitidos (filtre por data_admissao). Inclui desligados depois."
    - name: cooperados_com_cartao_ativo
      expr: COUNT(1) FILTER (WHERE ativo AND tem_cartao_ativo)
      comment: "Cooperados ativos com pelo menos um cartão em situação Ativo"
    - name: pct_cartao_ativo
      expr: MEASURE(cooperados_com_cartao_ativo) / MEASURE(cooperados_ativos)
      comment: "Cooperados ativos com cartão ativo / cooperados ativos"
    - name: tomadores
      expr: COUNT(1) FILTER (WHERE tomador_credito)
      comment: "Cooperados com contrato no último fechamento"
    - name: inadimplentes
      expr: COUNT(1) FILTER (WHERE inadimplente)
      comment: "Cooperados com algum contrato com atraso > 90 dias no último fechamento"
    - name: pct_inadimplencia
      expr: MEASURE(inadimplentes) / MEASURE(tomadores)
      comment: "Inadimplentes / tomadores, no último fechamento"
    - name: saldo_devedor_total
      expr: SUM(saldo_devedor)
      comment: "Saldo devedor no último fechamento (R$)"
$$;

-- Conferência da Metric View (esperado: 10.424 · 52,66% · 4,04%)
SELECT MEASURE(cooperados_ativos)  AS ativos,
       MEASURE(pct_cartao_ativo)   AS pct_cartao,
       MEASURE(pct_inadimplencia)  AS pct_inad
FROM mv_indicadores_ref;
