# Ambiente do Treinamento 3

Usa os ambientes do **Treinamento 1** (dados fictícios + Genie Agent) e do **Treinamento 2** (atendimentos + Metric Views + dashboard) e acrescenta os objetos de referência e o sandbox de criação.

| Arquivo | Para quê |
|---|---|
| [`01_base_consolidada_e_metric_view.sql`](01_base_consolidada_e_metric_view.sql) | `atendimentos_rotulados` (Lab 4), `base_cooperados_ref` (referência do Lab 5), `mv_indicadores_ref` (gabarito do Lab 3A) |
| [`02_acessos_e_sandbox.sql`](02_acessos_e_sandbox.sql) | Grupo `treinamento-ws3`, leitura, sandbox `ws3_sandbox`, controles e limpeza |
| [`../../treinamento-2-sql/ambiente/dados/atendimentos_rotulados.csv`](../../treinamento-2-sql/ambiente/dados/atendimentos_rotulados.csv) | 60 atendimentos com o motivo correto (gerado por `gerar_atendimentos.py` do T2) |
| [`../notebooks/`](../notebooks) | Notebook com erros (Lab 2), gabarito corrigido e notebook de AI Functions (Lab 4), em formato de notebook Databricks (`.py`) |

## Passo a passo

1. Ambiente do T1: [`../../ambiente/README.md`](../../ambiente/README.md).
2. Ambiente do T2: [`../../treinamento-2-sql/ambiente/README.md`](../../treinamento-2-sql/ambiente/README.md).
3. Envie `atendimentos_rotulados.csv` para `/Volumes/treinamento/genie_one_ficticio/arquivos/` e rode `01_base_consolidada_e_metric_view.sql` (warehouse Serverless). Confira: 12.000 · 10.424 · 5.489 · 3.615 · 146, e a Metric View com 10.424 · 52,66% · 4,04%.
4. Rode `02_acessos_e_sandbox.sql` (partes A e B) e peça ao admin os controles da parte C.
5. Importe os notebooks de `../notebooks/` em `/Workspace/Shared/Treinamento-WS3/` (os participantes clonam para a própria pasta).
6. Depois da sessão: parte D (limpeza).
