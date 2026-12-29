# Ambiente do Treinamento 2

O Treinamento 2 usa o **mesmo ambiente fictício do Treinamento 1** e acrescenta: textos de atendimento (AI Functions), duas Metric Views, um dashboard publicado, um segundo Genie Agent "sem curadoria" (para a divergência do Lab 4) e, se aprovado, um sandbox de criação.

| Arquivo | Para quê |
|---|---|
| [`gerar_atendimentos.py`](gerar_atendimentos.py) | Gera `dados/atendimentos.csv` (400 textos fictícios), ligado aos cooperados do T1 |
| [`dados/atendimentos.csv`](dados/atendimentos.csv) | Gerado com `--seed 42` |
| [`01_atendimentos_e_metric_views.sql`](01_atendimentos_e_metric_views.sql) | Tabela `atendimentos`, `atendimentos_classificados` (IA rodada uma vez), `mv_cooperados`, `mv_credito` |
| [`02_acessos_e_sandbox.sql`](02_acessos_e_sandbox.sql) | Permissões do grupo `treinamento-ws2`, sandbox (opção B/C) e limpeza |
| [`dashboard-construcao.md`](dashboard-construcao.md) | Datasets, widgets e publicação do dashboard do Lab 3 |
| [`../instrutor/gabarito.sql`](../instrutor/gabarito.sql) | Gabarito de todos os labs, divergências do Lab 4 e consulta do alerta |

## Passo a passo

### 1. Ambiente do Treinamento 1
Siga [`../../ambiente/README.md`](../../ambiente/README.md): dados fictícios, tabelas e Genie Agent **Cooperados (Treinamento)**.

### 2. Atendimentos e Metric Views
1. (Opcional) `python3 -I gerar_atendimentos.py` para regerar os textos.
2. Envie `dados/atendimentos.csv` para `/Volumes/treinamento/genie_one_ficticio/arquivos/`.
3. Rode `01_atendimentos_e_metric_views.sql` num warehouse **Serverless ou Pro** (AI Functions não rodam no Classic; Metric Views com joins aninhados exigem runtime recente).
4. Confira: 400 atendimentos, 10.424 ativos na `mv_cooperados`, 4,04% na `mv_credito` em 30/11/2026.

### 3. Dashboard e alerta
1. Crie e publique o dashboard seguindo [`dashboard-construcao.md`](dashboard-construcao.md).
2. Crie o **alerta de demonstração** com a última consulta do `gabarito.sql` (condição: `pct_inadimplencia > 4`). Só o instrutor cria.

### 4. Genie Agents do Lab 4

| Agent | Configuração | Uso |
|---|---|---|
| **Cooperados (Treinamento)** | O do T1: instruções, definições, exemplos de SQL ([configuração](../../ambiente/genie-agent-configuracao.md)). Acrescente `mv_cooperados` e `mv_credito` | Mostrar a curadoria por dentro |
| **Cooperados (sem curadoria)** | Mesmas tabelas, **sem** instruções, sinônimos ou exemplos de SQL | Provocar a divergência proposital |

Compartilhe os dois com o grupo `treinamento-ws2` (CAN RUN). **Na véspera**, faça a pergunta *"Qual o percentual de cooperados inadimplentes?"* nos dois agents e anote o SQL gerado. Se o agent sem curadoria acertar, use as divergências fixas D1–D3 do gabarito.

### 5. Acessos
Rode a parte A de `02_acessos_e_sandbox.sql`. Peça ao admin do workspace:
- entitlements **Consumer + Databricks SQL access** para o grupo `treinamento-ws2`;
- **CAN USE** no warehouse do treinamento (Serverless, Small, com limite de clusters).

### 6. Sandbox (somente opção B ou C)
Rode a parte B de `02_acessos_e_sandbox.sql`, crie a pasta `/Workspace/Shared/Treinamento-WS2` e, **depois da sessão**, a parte C (limpeza).
