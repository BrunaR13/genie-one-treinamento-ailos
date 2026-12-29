-- =============================================================================
-- Treinamento Genie One (Ailos) · criação das tabelas com DADOS FICTÍCIOS
-- =============================================================================
-- Pré-requisitos
--   1. Ajuste o catálogo e o schema abaixo (procure e substitua
--      "treinamento.genie_one_ficticio" se quiser outro nome).
--   2. Rode até o CREATE VOLUME, envie os 5 CSVs de ./dados para o volume
--      (Catalog Explorer > volume > Upload, ou:
--        databricks fs cp ./dados dbfs:/Volumes/treinamento/genie_one_ficticio/arquivos --recursive --profile <perfil>)
--   3. Rode o restante do script num SQL Warehouse.
-- Os COMMENTs de tabela e coluna são lidos pelo Genie: não remova.
-- =============================================================================

CREATE CATALOG IF NOT EXISTS treinamento;
CREATE SCHEMA IF NOT EXISTS treinamento.genie_one_ficticio
  COMMENT 'Dados FICTÍCIOS para o treinamento Genie One de usuários de negócio. Não contém informação real de cooperados.';
USE treinamento.genie_one_ficticio;

CREATE VOLUME IF NOT EXISTS arquivos COMMENT 'CSVs de origem dos dados fictícios do treinamento';

-- >>> Envie os CSVs para /Volumes/treinamento/genie_one_ficticio/arquivos/ antes de continuar <<<

-- -----------------------------------------------------------------------------
-- cooperativas
-- -----------------------------------------------------------------------------
CREATE OR REPLACE TABLE cooperativas (
  id_cooperativa   INT    NOT NULL COMMENT 'Identificador da cooperativa',
  nome_cooperativa STRING NOT NULL COMMENT 'Nome da cooperativa, como aparece nos sistemas (ex.: Cooperativa Vale Verde)',
  uf_sede          STRING          COMMENT 'UF da sede da cooperativa',
  CONSTRAINT pk_cooperativas PRIMARY KEY (id_cooperativa)
) COMMENT 'Cooperativas singulares do sistema (fictícias).';

INSERT INTO cooperativas
SELECT * FROM read_files('/Volumes/treinamento/genie_one_ficticio/arquivos/cooperativas.csv',
  format => 'csv', header => true,
  schema => 'id_cooperativa INT, nome_cooperativa STRING, uf_sede STRING');

-- -----------------------------------------------------------------------------
-- postos_atendimento
-- -----------------------------------------------------------------------------
CREATE OR REPLACE TABLE postos_atendimento (
  id_posto       INT    NOT NULL COMMENT 'Identificador do posto de atendimento (PA)',
  id_cooperativa INT    NOT NULL COMMENT 'Cooperativa à qual o posto pertence',
  nome_posto     STRING          COMMENT 'Nome do posto de atendimento (PA). Sinônimos: agência, PA',
  cidade         STRING          COMMENT 'Cidade do posto',
  uf             STRING          COMMENT 'UF do posto',
  CONSTRAINT pk_postos PRIMARY KEY (id_posto),
  CONSTRAINT fk_postos_coop FOREIGN KEY (id_cooperativa) REFERENCES cooperativas
) COMMENT 'Postos de atendimento (PAs), equivalentes às agências, de cada cooperativa.';

INSERT INTO postos_atendimento
SELECT * FROM read_files('/Volumes/treinamento/genie_one_ficticio/arquivos/postos_atendimento.csv',
  format => 'csv', header => true,
  schema => 'id_posto INT, id_cooperativa INT, nome_posto STRING, cidade STRING, uf STRING');

-- -----------------------------------------------------------------------------
-- cooperados
-- -----------------------------------------------------------------------------
CREATE OR REPLACE TABLE cooperados (
  id_cooperado       BIGINT NOT NULL COMMENT 'Identificador do cooperado (anônimo)',
  tipo_pessoa        STRING NOT NULL COMMENT 'PF = pessoa física, PJ = pessoa jurídica',
  segmento           STRING          COMMENT 'Segmento de relacionamento do cooperado',
  id_cooperativa     INT    NOT NULL COMMENT 'Cooperativa do cooperado',
  id_posto           INT             COMMENT 'Posto de atendimento (PA) de relacionamento',
  data_admissao      DATE   NOT NULL COMMENT 'Data de admissão (entrada) do cooperado na cooperativa',
  data_desligamento  DATE            COMMENT 'Data de desligamento (saída). Nula para quem continua associado',
  situacao_cadastral STRING NOT NULL COMMENT 'Situação atual: Ativo ou Desligado',
  CONSTRAINT pk_cooperados PRIMARY KEY (id_cooperado),
  CONSTRAINT fk_cooperados_coop FOREIGN KEY (id_cooperativa) REFERENCES cooperativas,
  CONSTRAINT fk_cooperados_posto FOREIGN KEY (id_posto) REFERENCES postos_atendimento
) COMMENT 'Cadastro de cooperados (fictício). Um cooperado está ativo numa data D se data_admissao <= D e (data_desligamento é nula ou > D). Dados até 28/12/2026.';

INSERT INTO cooperados
SELECT * FROM read_files('/Volumes/treinamento/genie_one_ficticio/arquivos/cooperados.csv',
  format => 'csv', header => true,
  schema => 'id_cooperado BIGINT, tipo_pessoa STRING, segmento STRING, id_cooperativa INT, id_posto INT, data_admissao DATE, data_desligamento DATE, situacao_cadastral STRING');

-- -----------------------------------------------------------------------------
-- cartoes
-- -----------------------------------------------------------------------------
CREATE OR REPLACE TABLE cartoes (
  id_cartao             BIGINT NOT NULL COMMENT 'Identificador do cartão',
  id_cooperado          BIGINT NOT NULL COMMENT 'Cooperado titular do cartão',
  produto               STRING          COMMENT 'Produto do cartão: Débito, Crédito ou Múltiplo',
  data_emissao          DATE            COMMENT 'Data de emissão do cartão',
  situacao_cartao       STRING          COMMENT 'Situação atual do cartão: Ativo, Bloqueado ou Cancelado',
  data_cancelamento     DATE            COMMENT 'Data de cancelamento, quando cancelado',
  data_ultima_transacao DATE            COMMENT 'Data da última transação do cartão. Nula se nunca usado ou sem uso recente',
  CONSTRAINT pk_cartoes PRIMARY KEY (id_cartao),
  CONSTRAINT fk_cartoes_coop FOREIGN KEY (id_cooperado) REFERENCES cooperados
) COMMENT 'Cartões dos cooperados (fictício). Cartão ativo = situacao_cartao = ''Ativo''. Dados até 28/12/2026.';

INSERT INTO cartoes
SELECT * FROM read_files('/Volumes/treinamento/genie_one_ficticio/arquivos/cartoes.csv',
  format => 'csv', header => true,
  schema => 'id_cartao BIGINT, id_cooperado BIGINT, produto STRING, data_emissao DATE, situacao_cartao STRING, data_cancelamento DATE, data_ultima_transacao DATE');

-- -----------------------------------------------------------------------------
-- posicao_credito_mensal
-- -----------------------------------------------------------------------------
CREATE OR REPLACE TABLE posicao_credito_mensal (
  data_referencia  DATE          NOT NULL COMMENT 'Data do fechamento mensal (último dia do mês). O fechamento mais recente é 30/11/2026',
  id_contrato      BIGINT        NOT NULL COMMENT 'Identificador do contrato de crédito',
  id_cooperado     BIGINT        NOT NULL COMMENT 'Cooperado tomador do crédito',
  modalidade       STRING                 COMMENT 'Modalidade de crédito',
  data_contratacao DATE                   COMMENT 'Data de contratação do crédito',
  valor_contratado DECIMAL(15,2)          COMMENT 'Valor original contratado, em R$',
  saldo_devedor    DECIMAL(15,2)          COMMENT 'Saldo devedor na data de referência, em R$',
  dias_atraso      INT                    COMMENT 'Dias de atraso do contrato na data de referência (0 = em dia)',
  CONSTRAINT pk_posicao PRIMARY KEY (data_referencia, id_contrato),
  CONSTRAINT fk_posicao_coop FOREIGN KEY (id_cooperado) REFERENCES cooperados
) COMMENT 'Foto mensal da carteira de crédito (fictício): uma linha por contrato por fechamento, de 31/12/2025 a 30/11/2026. Para "posição atual" use o fechamento mais recente.';

INSERT INTO posicao_credito_mensal
SELECT * FROM read_files('/Volumes/treinamento/genie_one_ficticio/arquivos/posicao_credito_mensal.csv',
  format => 'csv', header => true,
  schema => 'data_referencia DATE, id_contrato BIGINT, id_cooperado BIGINT, modalidade STRING, data_contratacao DATE, valor_contratado DECIMAL(15,2), saldo_devedor DECIMAL(15,2), dias_atraso INT');

-- -----------------------------------------------------------------------------
-- Conferência rápida (esperado com --seed 42: 5 / 30 / 12000 / 9294 / 5090)
-- -----------------------------------------------------------------------------
SELECT 'cooperativas' AS tabela, COUNT(*) AS linhas FROM cooperativas
UNION ALL SELECT 'postos_atendimento', COUNT(*) FROM postos_atendimento
UNION ALL SELECT 'cooperados', COUNT(*) FROM cooperados
UNION ALL SELECT 'cartoes', COUNT(*) FROM cartoes
UNION ALL SELECT 'contratos (distintos)', COUNT(DISTINCT id_contrato) FROM posicao_credito_mensal;
