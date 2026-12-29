-- =============================================================================
-- Treinamento 3 · acessos e sandbox de criação
-- =============================================================================
-- Grupo da turma: `treinamento-ws3` (ajuste se preciso).
-- Entitlement: Workspace access (o perfil deste treinamento), configurado pelo admin.
-- Regra: criação APENAS no schema de treinamento; leitura só dos dados fictícios.
-- =============================================================================

-- A. Leitura dos dados fictícios
GRANT USE CATALOG ON CATALOG treinamento TO `treinamento-ws3`;
GRANT USE SCHEMA, SELECT ON SCHEMA treinamento.genie_one_ficticio TO `treinamento-ws3`;
GRANT READ VOLUME ON VOLUME treinamento.genie_one_ficticio.arquivos TO `treinamento-ws3`;

-- B. Sandbox de criação (Labs 2 a 5)
CREATE SCHEMA IF NOT EXISTS treinamento.ws3_sandbox
  COMMENT 'Sandbox do Treinamento 3. Só dados fictícios. Objetos com sufixo das iniciais do participante. Limpo após a sessão.';

GRANT USE SCHEMA, CREATE TABLE, CREATE MATERIALIZED VIEW, CREATE FUNCTION, CREATE VOLUME
  ON SCHEMA treinamento.ws3_sandbox TO `treinamento-ws3`;
-- CREATE TABLE cobre tabelas e views (inclusive Metric Views).
-- CREATE VOLUME: necessário se as skills compartilhadas forem publicadas num volume.

-- Convenção de nomes para não haver colisão entre participantes:
--   treinamento.ws3_sandbox.<objeto>_<iniciais>   ex.: mv_indicadores_brr, base_cooperados_brr

-- Compute: serverless (notebooks e SQL) ou cluster com DBR 17.3+ (AI Functions,
-- alinhado à descontinuação em runtimes anteriores a 17.3 a partir de 15/01/2027).
-- Dar CAN USE no warehouse e, se houver, na política de cluster do treinamento.

-- C. Controles de workspace (admin, fora do SQL) · ver ../instrutor/checklist-preparacao.md
--   - Upload de dados pela interface: conforme a política da Ailos (avaliar desabilitar).
--   - Conectores externos (MCP) indisponíveis ou restritos para o grupo.
--   - Pasta /Workspace/Shared/Treinamento-WS3 para notebooks, dashboards, Designer e Genie Agents.

-- D. Limpeza após a sessão
-- DROP SCHEMA IF EXISTS treinamento.ws3_sandbox CASCADE;
-- + apagar /Workspace/Shared/Treinamento-WS3, jobs agendados no Lab 5,
--   agendamentos do Genie One/Genie Code, alertas e Genie Agents dos participantes.
