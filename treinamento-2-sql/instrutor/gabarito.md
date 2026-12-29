# Gabarito do Treinamento 2 (uso do instrutor)

Consultas completas em [`gabarito.sql`](gabarito.sql). Números calculados sobre os dados fictícios com `--seed 42` (recalcule com `python3 -I ferramentas/calcular_gabarito_t2.py ambiente/dados`).

> ⚠️ O SQL ainda **não foi executado num workspace**; os números vêm do cálculo em Python sobre os CSVs. Rode o `gabarito.sql` antes da turma e confira.

**Datas dos dados:** cadastro e cartões até **28/12/2026** · crédito com fechamentos mensais de **31/12/2025 a 30/11/2026** · atendimentos de **01/07 a 28/12/2026**.

---

## Lab 1 · Parte A

| Tabela | Chave primária | Liga com |
|---|---|---|
| cooperativas | id_cooperativa | postos, cooperados |
| postos_atendimento | id_posto | cooperativas |
| cooperados | id_cooperado | cooperativas, postos, cartões, crédito, atendimentos |
| cartoes | id_cartao | cooperados |
| posicao_credito_mensal | **(data_referencia, id_contrato)** | cooperados |
| atendimentos | id_atendimento | cooperados |

- Cada contrato aparece **uma vez por fechamento** (até 12 vezes). Último fechamento: **30/11/2026**.
- Fato: `posicao_credito_mensal`, `cartoes`, `atendimentos`. Dimensão: `cooperativas`, `postos_atendimento`. `cooperados` é dimensão, mas também tem eventos (admissão e desligamento).

## Lab 1 · Parte B

| # | Resultado esperado | Ponto de atenção |
|---|---|---|
| 1 | **218 linhas** (203 ainda ativos; 188 PF) | `BETWEEN` inclui as duas pontas |
| 2 | **60 linhas** (12 meses × 5 cooperativas), total **1.653**. Vale Verde 463 · Serra Azul 380 · Rio Claro 320 · Litoral Sul 253 · Campos Gerais 237 | Mês com menos admissões: nov/26 (99) |
| 3 | **383** admitidos · **162** com cartão ativo · **42,3%** | Com `COUNT(*)` o número sobe: cooperado com 2 cartões conta 2 vezes |
| 4 | % sobre **tomadores**: Campos Gerais **5,88%** · Rio Claro 4,37% · Vale Verde 3,69% · Serra Azul 3,67% · Litoral Sul 3,20%. Total 4,04% | Sobre **ativos** os números caem (Vale Verde 1,23%). Agregar por cooperado antes de contar |
| 5 | jan **9.422** · fev 9.534 · mar 9.646 · abr 9.758 · mai 9.871 · jun 9.951 · jul 10.019 · ago 10.160 · set 10.271 · out 10.378 · nov 10.405 · dez **10.424** | `situacao_cadastral` só serve para hoje; o passado exige as datas |

Detalhe da consulta 4 (último fechamento, 30/11/2026):

| Cooperativa | Inadimplentes | Tomadores | % tomadores | % ativos | % saldo |
|---|---|---|---|---|---|
| Campos Gerais | 30 | 510 | 5,88% | 2,01% | 4,45% |
| Rio Claro | 28 | 641 | 4,37% | 1,54% | 2,47% |
| Vale Verde | 38 | 1.030 | 3,69% | 1,23% | 3,42% |
| Serra Azul | 32 | 871 | 3,67% | 1,37% | 2,73% |
| Litoral Sul | 18 | 563 | 3,20% | 1,08% | 1,90% |

## Lab 2 · AI Functions

Os resultados da IA podem variar um pouco entre execuções. Por isso não há números fixos; confira na tabela `atendimentos_classificados` gerada antes da turma.

- `motivo_registrado` (atendente): Cartão 98 · Crédito 95 · PIX 61 · Conta corrente 55 · Atendimento 49 · **Outros 42**. Cerca de 15% foi colocado genérico ou errado de propósito.
- Esperado: a IA distribui os **42 "Outros"** entre as 5 categorias e discorda do atendente em ~10–15% das linhas.
- `ai_extract`: textos sem valor (ex.: "segunda via", "app travando") devem voltar com `valor` nulo, um bom exemplo de "conferir a amostra".
- Antes de rodar o exercício 3 na turma, anote aqui a matriz atendente × IA gerada no ambiente:

| Atendente \ IA | Cartão | Crédito | Conta corrente | PIX | Atendimento |
|---|---|---|---|---|---|
| Outros | | | | | |

## Lab 3 · Metric Views

| Exercício | Resultado | Por quê |
|---|---|---|
| Consulta 1 na `mv_cooperados` | **218** = Lab 1 | Mesma definição (admissão pela data) |
| Consulta 2 na `mv_cooperados` | igual ao Lab 1 (1.653 em 2026) | |
| Consulta 4 na `mv_credito` | igual ao Lab 1 **se** o participante usou tomadores | Quem usou ativos vê 1,23% × 3,69%: diferença de **definição** |
| Consulta 5 na `mv_cooperados` | **não dá** | A Metric View é foto atual; só tem `cooperados_ativos_hoje` (10.424) |
| `saldo_devedor` sem filtro | **R$ 437,75 mi** | Soma 12 fechamentos. Correto em 30/11: **R$ 44,75 mi**. Saldo é semiaditivo |

Evolução da inadimplência (`pct_inadimplencia` por fechamento): dez/25 2,93% · jan 2,83% · fev 3,17% · mar 3,20% · abr 3,11% · mai 3,16% · jun 2,78% · jul 2,87% · ago 3,17% · set 3,62% · out 3,72% · **nov 4,04%**.

## Lab 4 · Divergências preparadas

| | SQL | Resultado | Diagnóstico | Checklist |
|---|---|---|---|---|
| ✅ | Correto: último fechamento, por cooperado, sobre tomadores | **4,04%** (146 / 3.615) | | |
| D1 | Sem filtro de `data_referencia` | **12,01%** (501 / 4.170) | Conta quem atrasou em qualquer mês | 2 · período |
| D2 | Conta contratos em vez de cooperados | **3,40%** (147 / 4.324) | A pergunta era sobre cooperados | 3 · definição |
| D3 | "Ativos com cartão ativo" com `COUNT(*)` no JOIN | **6.279** em vez de **5.489** | Cooperado com 2 cartões conta 2 vezes | 4 · duplicidade |

**Como provocar a divergência ao vivo:** fazer a pergunta no Genie Agent **Cooperados (sem curadoria)**, que tem as mesmas tabelas e nenhuma instrução (ver [ambiente/README.md](../ambiente/README.md#4-genie-agents-do-lab-4)). Ele tende a esquecer a data de referência (D1) ou contar contratos (D2). Como o Genie não é determinístico, **teste na véspera**; se ele acertar, apresente D1–D3 do `gabarito.sql` como "SQL que o Genie gerou para outro colega".
