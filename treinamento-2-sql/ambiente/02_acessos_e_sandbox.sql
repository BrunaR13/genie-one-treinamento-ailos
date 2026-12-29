-- =============================================================================
-- Treinamento 2 · acessos da turma e sandbox (opção B / C)
-- =============================================================================
-- Grupo da turma: `treinamento-ws2` (nome sugerido no plano; ajuste se preciso).
-- Entitlements do grupo (Consumer + Databricks SQL access) são configurados pelo
-- admin do workspace em Settings > Identity and access > Groups, não por SQL.
-- =============================================================================

-- -----------------------------------------------------------------------------
-- A. Leitura dos dados fictícios (todas as opções)
-- -----------------------------------------------------------------------------
GRANT USE CATALOG ON CATALOG treinamento TO `treinamento-ws2`;
GRANT USE SCHEMA, SELECT ON SCHEMA treinamento.genie_one_ficticio TO `treinamento-ws2`;
-- (Metric Views e tabelas do schema ficam cobertas pelo SELECT no schema.)

-- Warehouse dedicado: dar CAN USE ao grupo pela UI (SQL Warehouses > Permissions).
-- Sugestão: Serverless, Small, máx. 2 clusters, auto stop 10 min.

-- -----------------------------------------------------------------------------
-- B. Sandbox para criação (somente opção B ou C)
-- -----------------------------------------------------------------------------
CREATE SCHEMA IF NOT EXISTS treinamento.ws2_sandbox
  COMMENT 'Sandbox TEMPORÁRIO do Treinamento 2. Só dados fictícios. Objetos removidos após a sessão.';

GRANT USE SCHEMA, CREATE TABLE, CREATE MATERIALIZED VIEW ON SCHEMA treinamento.ws2_sandbox TO `treinamento-ws2`;

-- Objetos de workspace (dashboards, Genie Agents, queries salvas):
--   1. Criar a pasta /Workspace/Shared/Treinamento-WS2 e dar CAN MANAGE ao grupo só nela.
--   2. Orientar os participantes a salvar tudo nessa pasta e NÃO compartilhar.
--   Observação: o entitlement Databricks SQL access permite criar dashboards e
--   Genie Agents em qualquer lugar onde o usuário tenha permissão de escrita (ex.:
--   a pasta pessoal). A restrição depende de permissões de pasta, de dados e de
--   política de uso, não do entitlement.

-- -----------------------------------------------------------------------------
-- C. Limpeza após a sessão
-- -----------------------------------------------------------------------------
-- 1. Remover o sandbox e os objetos criados nele
-- DROP SCHEMA IF EXISTS treinamento.ws2_sandbox CASCADE;

-- 2. Revogar a criação (manter só leitura, se a turma continuar usando os dados)
-- REVOKE CREATE TABLE, CREATE MATERIALIZED VIEW ON SCHEMA treinamento.ws2_sandbox FROM `treinamento-ws2`;

-- 3. Workspace (fora do SQL):
--    - apagar /Workspace/Shared/Treinamento-WS2 (dashboards e Genie Agents criados);
--    - procurar dashboards/agents criados pelos participantes fora da pasta
--      (lista de dashboards e de Genie Agents, filtro por dono);
--    - remover o grupo `treinamento-ws2` ou o entitlement Databricks SQL access, conforme a política.
