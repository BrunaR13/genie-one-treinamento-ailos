-- =============================================================================
-- Treinamento 2 (Genie One + SQL) · objetos adicionais sobre os dados fictícios
-- =============================================================================
-- Pré-requisito: o ambiente do Treinamento 1 já criado
--   (../../ambiente/01_criar_tabelas.sql → treinamento.genie_one_ficticio).
-- Este script cria:
--   1. a tabela atendimentos (textos fictícios para AI Functions, Lab 2)
--   2. a tabela atendimentos_classificados (rodada UMA vez pelo instrutor; evita
--      que 30 pessoas rodem ai_classify nas 400 linhas)
--   3. as Metric Views mv_cooperados e mv_credito (Lab 3)
-- Rode num SQL Warehouse Serverless ou Pro (AI Functions não rodam no Classic).
-- Antes: envie dados/atendimentos.csv para /Volumes/treinamento/genie_one_ficticio/arquivos/
-- =============================================================================
USE treinamento.genie_one_ficticio;

-- -----------------------------------------------------------------------------
-- 1. atendimentos
-- -----------------------------------------------------------------------------
CREATE OR REPLACE TABLE atendimentos (
  id_atendimento    BIGINT NOT NULL COMMENT 'Identificador do atendimento',
  id_cooperado      BIGINT NOT NULL COMMENT 'Cooperado atendido',
  data_atendimento  DATE   NOT NULL COMMENT 'Data do atendimento',
  canal             STRING          COMMENT 'Canal: App, Telefone, Posto de atendimento, Chat ou Ouvidoria',
  motivo_registrado STRING          COMMENT 'Motivo marcado pelo atendente (pode estar genérico ou errado)',
  texto_atendimento STRING          COMMENT 'Relato do cooperado em texto livre (fictício, sem dados pessoais)',
  CONSTRAINT pk_atendimentos PRIMARY KEY (id_atendimento),
  CONSTRAINT fk_atendimentos_coop FOREIGN KEY (id_cooperado) REFERENCES cooperados
) COMMENT 'Atendimentos fictícios (jul a dez/2026) para exercícios de AI Functions.';

INSERT INTO atendimentos
SELECT * FROM read_files('/Volumes/treinamento/genie_one_ficticio/arquivos/atendimentos.csv',
  format => 'csv', header => true, multiLine => true,
  schema => 'id_atendimento BIGINT, id_cooperado BIGINT, data_atendimento DATE, canal STRING, motivo_registrado STRING, texto_atendimento STRING');

SELECT COUNT(*) AS linhas FROM atendimentos;  -- esperado: 400

-- -----------------------------------------------------------------------------
-- 2. atendimentos_classificados (instrutor roda uma vez, antes da turma)
-- -----------------------------------------------------------------------------
CREATE OR REPLACE TABLE atendimentos_classificados
COMMENT 'Atendimentos com motivo classificado e campos extraídos por AI Functions (gerado uma vez pelo instrutor).'
AS
SELECT a.*,
  ai_classify(texto_atendimento,
              '["Cartão","Crédito","Conta corrente","PIX","Atendimento"]',
              map('version', '2.0')):response[0]::STRING                       AS motivo_ia,
  ex:response:produto::STRING                                                   AS produto_ia,
  ex:response:valor::DOUBLE                                                     AS valor_ia,
  ex:response:data::STRING                                                      AS data_mencionada_ia
FROM (
  SELECT *,
    ai_extract(texto_atendimento,
               '{"produto":{"type":"string","description":"produto ou serviço citado"},"valor":{"type":"number","description":"valor em reais citado no texto"},"data":{"type":"string","description":"data citada no texto, formato DD/MM/AAAA"}}',
               map('version', '2.0')) AS ex
  FROM atendimentos
) a;

-- -----------------------------------------------------------------------------
-- 3a. Metric View de cooperados (foto atual do cadastro)
-- -----------------------------------------------------------------------------
CREATE OR REPLACE VIEW mv_cooperados
WITH METRICS
LANGUAGE YAML
AS $$
  version: 1.1
  source: treinamento.genie_one_ficticio.cooperados
  comment: "Indicadores de cooperados (fictícios). Foto ATUAL do cadastro: não calcula ativos no fim de meses passados."
  joins:
    - name: dim_cooperativa
      source: treinamento.genie_one_ficticio.cooperativas
      'on': source.id_cooperativa = dim_cooperativa.id_cooperativa
    - name: dim_posto
      source: treinamento.genie_one_ficticio.postos_atendimento
      'on': source.id_posto = dim_posto.id_posto
  dimensions:
    - name: cooperativa
      expr: dim_cooperativa.nome_cooperativa
      comment: "Nome da cooperativa"
    - name: posto_atendimento
      expr: dim_posto.nome_posto
      comment: "Posto de atendimento (PA)"
    - name: tipo_pessoa
      expr: source.tipo_pessoa
      comment: "PF ou PJ"
    - name: segmento
      expr: source.segmento
    - name: data_admissao
      expr: source.data_admissao
    - name: mes_admissao
      expr: "DATE_TRUNC('MONTH', source.data_admissao)"
    - name: situacao_cadastral
      expr: source.situacao_cadastral
  measures:
    - name: admissoes
      expr: COUNT(1)
      comment: "Cooperados admitidos (inclui quem foi desligado depois). Filtre por data_admissao."
    - name: cooperados_ativos_hoje
      expr: COUNT(1) FILTER (WHERE source.data_desligamento IS NULL)
      comment: "Cooperados sem data de desligamento (definição oficial do treinamento)"
    - name: desligados
      expr: COUNT(1) FILTER (WHERE source.data_desligamento IS NOT NULL)
$$;

-- -----------------------------------------------------------------------------
-- 3b. Metric View de crédito (foto mensal da carteira)
-- -----------------------------------------------------------------------------
CREATE OR REPLACE VIEW mv_credito
WITH METRICS
LANGUAGE YAML
AS $$
  version: 1.1
  source: treinamento.genie_one_ficticio.posicao_credito_mensal
  comment: "Indicadores da carteira de crédito (fictícios), por fechamento mensal. SEMPRE filtre data_referencia: saldos de meses diferentes não podem ser somados."
  joins:
    - name: dim_cooperado
      source: treinamento.genie_one_ficticio.cooperados
      'on': source.id_cooperado = dim_cooperado.id_cooperado
      joins:
        - name: dim_cooperativa
          source: treinamento.genie_one_ficticio.cooperativas
          'on': dim_cooperado.id_cooperativa = dim_cooperativa.id_cooperativa
  dimensions:
    - name: data_referencia
      expr: source.data_referencia
      comment: "Fechamento mensal. O mais recente é 30/11/2026."
    - name: cooperativa
      expr: dim_cooperado.dim_cooperativa.nome_cooperativa
    - name: tipo_pessoa
      expr: dim_cooperado.tipo_pessoa
    - name: modalidade
      expr: source.modalidade
  measures:
    - name: tomadores
      expr: COUNT(DISTINCT source.id_cooperado)
      comment: "Cooperados com pelo menos um contrato no fechamento"
    - name: inadimplentes
      expr: COUNT(DISTINCT source.id_cooperado) FILTER (WHERE source.dias_atraso > 90)
      comment: "Cooperados com pelo menos um contrato com atraso > 90 dias"
    - name: pct_inadimplencia
      expr: MEASURE(inadimplentes) / MEASURE(tomadores)
      comment: "Inadimplentes / tomadores (definição oficial do treinamento)"
    - name: contratos
      expr: COUNT(DISTINCT source.id_contrato)
    - name: saldo_devedor
      expr: SUM(source.saldo_devedor)
      comment: "Saldo em R$. Semiaditivo: não some fechamentos diferentes."
    - name: saldo_inadimplente
      expr: SUM(source.saldo_devedor) FILTER (WHERE source.dias_atraso > 90)
    - name: pct_saldo_inadimplente
      expr: MEASURE(saldo_inadimplente) / MEASURE(saldo_devedor)
$$;

-- Conferência rápida (esperado: 10.424 ativos; 4,04% em 30/11/2026)
SELECT MEASURE(cooperados_ativos_hoje) AS ativos FROM mv_cooperados;
SELECT data_referencia, MEASURE(pct_inadimplencia) AS pct
FROM mv_credito WHERE data_referencia = DATE'2026-11-30' GROUP BY ALL;
