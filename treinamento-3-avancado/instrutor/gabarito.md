# Gabarito do Treinamento 3 (uso do instrutor)

Números sobre os dados fictícios com `--seed 42`. Recalcule com `python3 -I ferramentas/calcular_gabarito_t3.py ambiente/dados` (e `calcular_gabarito.py` / `calcular_gabarito_t2.py`).

> ⚠️ SQL e notebooks **ainda não foram executados num workspace**. Rode antes da turma.

## Lab 1

| Parte | Resposta esperada |
|---|---|
| A1 · Admitidos Vale Verde ago–dez/26 | **218** (ago 64 · set 45 · out 42 · nov 20 · dez 47) |
| A2 · Inadimplência atual | **4,04%** (146 / 3.615 tomadores, 30/11/2026) |
| A3 · Cartão ativo, admitidos 90 dias | **162 / 383 = 42,3%** |
| A4 · Ativos no fim de cada mês | 9.422 (jan) → **10.424** (dez) |
| C · Projeção jan–mar/27 | Tendência linear de 2026 (+96/mês): **≈10.611 · 10.707 · 10.803**. Só os últimos 3 meses (+51/mês): **≈10.577 em mar/27**. A diferença é o ponto da discussão |

## Lab 2 · Notebook com erros

| # | Erro | Efeito | Correção |
|---|---|---|---|
| 1 | `data_admisao` | Quebra (`UNRESOLVED_COLUMN`) | `data_admissao` |
| 2 | `isNotNull()` no filtro de ativos | **1.576** (desligados) em vez de **10.424** | `isNull()` |
| 3 | `F.month()` | Mistura jan/25 com jan/26 | `F.date_trunc("month", ...)` |

Versão corrigida: [`notebooks/lab2_gabarito_corrigido.py`](../notebooks/lab2_gabarito_corrigido.py).

## Lab 3 · Metric View e Genie Agent

`mv_indicadores_ref` (gabarito) em [`ambiente/01_base_consolidada_e_metric_view.sql`](../ambiente/01_base_consolidada_e_metric_view.sql).

| Medida | Valor |
|---|---|
| cooperados_ativos | **10.424** |
| cooperados_com_cartao_ativo / pct_cartao_ativo | **5.489 / 52,66%** |
| tomadores / inadimplentes / pct_inadimplencia | **3.615 / 146 / 4,04%** |
| admissoes em 2026 | **1.653** |

% cartão ativo por cooperativa: Vale Verde 52,6% · Serra Azul 51,9% · Rio Claro 53,6% · Litoral Sul 53,8% · Campos Gerais 51,4%.

Benchmarks e respostas: [`genie-agent/curadoria.md`](../genie-agent/curadoria.md#4-benchmarks). Pegadinha: "ativos no fim de cada mês" **não** é respondível pela Metric View (foto atual); o agent deve explicar a limitação.

Alerta "> 4%": dispara (4,04%).

## Lab 4 · AI Functions

- Acurácia do **atendente** na amostra rotulada: **53/60 = 88,3%**.
- Acurácia da **IA**: anotar após rodar no ambiente → `____`. Esperado: acima do atendente.
- Reclassificação: **42** atendimentos "Outros".

## Lab 5 · Designer

`base_cooperados_<iniciais>` deve bater com `base_cooperados_ref`: **12.000** linhas · **10.424** ativos · **5.489** ativos com cartão ativo · **3.615** tomadores · **146** inadimplentes. Se passar de 12.000 linhas, o participante juntou `cartoes` ou `posicao_credito_mensal` **sem agregar**.
