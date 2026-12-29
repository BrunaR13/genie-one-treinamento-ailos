# Genie Agent bem curado (Lab 3B)

Agent criado pelo participante sobre a **sua Metric View** (`treinamento.ws3_sandbox.mv_indicadores_<iniciais>`). Base: a configuração do [Treinamento 1](../../ambiente/genie-agent-configuracao.md), adaptada para Metric View.

## 1. Básico

| Campo | Valor |
|---|---|
| Título | Indicadores `<iniciais>` |
| Fonte | `treinamento.ws3_sandbox.mv_indicadores_<iniciais>` (só a Metric View: uma única fonte de fatos) |
| Warehouse | Serverless do treinamento |
| Compartilhamento | Nenhum (só você e o instrutor) |

## 2. Instruções gerais

```text
Responda em português do Brasil, de forma curta, para usuários de negócio da Ailos.
Use SEMPRE a Metric View e a função MEASURE() para as medidas; não recalcule métricas na mão.

DATAS
- Cadastro e cartões: posição atual (dados até 28/12/2026).
- Crédito: último fechamento mensal (30/11/2026). "Atual" em crédito = esse fechamento. Informe a data.
- "Últimos N dias": a partir de 28/12/2026 (última data com dados).

DEFINIÇÕES
- Cooperado ativo = medida cooperados_ativos.
- Admissões = medida admissoes filtrando data_admissao; inclui quem foi desligado depois.
- Inadimplência = medida pct_inadimplencia (inadimplentes / tomadores, atraso > 90 dias).
- Cartão ativo = medida pct_cartao_ativo (ativos com cartão ativo / ativos).

FORMATO
- Informe sempre premissas: período, filtros, definição e data de referência.
- Termine respostas com números com: "Resultado exploratório. Para uso oficial, valide com o time de dados."
- A Metric View não tem histórico de ativos por mês: se pedirem a evolução de ativos, explique a limitação.
```

## 3. Exemplos de SQL (trusted queries)

```sql
-- Admissões na Vale Verde de 01/08 a 31/12/2026, por mês (218)
SELECT mes_admissao, MEASURE(admissoes) AS admissoes
FROM treinamento.ws3_sandbox.mv_indicadores_<iniciais>
WHERE cooperativa = 'Cooperativa Vale Verde'
  AND data_admissao BETWEEN DATE'2026-08-01' AND DATE'2026-12-31'
GROUP BY ALL ORDER BY ALL;

-- % de inadimplência por cooperativa no último fechamento (total 4,04%)
SELECT cooperativa, MEASURE(tomadores) AS tomadores, MEASURE(inadimplentes) AS inadimplentes,
       MEASURE(pct_inadimplencia) AS pct_inadimplencia
FROM treinamento.ws3_sandbox.mv_indicadores_<iniciais>
GROUP BY ALL ORDER BY pct_inadimplencia DESC;

-- Admitidos nos últimos 90 dias com cartão ativo (162 de 383)
SELECT MEASURE(admissoes) AS admitidos, MEASURE(cooperados_com_cartao_ativo) AS com_cartao_ativo
FROM treinamento.ws3_sandbox.mv_indicadores_<iniciais>
WHERE data_admissao > DATE'2026-09-29';
```

## 4. Benchmarks

| # | Pergunta | Resposta esperada |
|---|---|---|
| 1 | Quantos cooperados foram admitidos entre agosto e dezembro de 2026 na Cooperativa Vale Verde? | 218 |
| 2 | Qual o percentual de cooperados inadimplentes atualmente? | 4,04% (146 de 3.615 tomadores, fechamento 30/11/2026) |
| 3 | Dos cooperados admitidos nos últimos 90 dias, quantos possuem cartão ativo? | 162 de 383 (42,3%) |
| 4 | Quantos cooperados ativos existem por cooperativa? | Vale Verde 3.108 · Serra Azul 2.344 · Rio Claro 1.823 · Litoral Sul 1.658 · Campos Gerais 1.491 |
| 5 | Qual o percentual de cooperados ativos com cartão ativo? | 52,66% (5.489 de 10.424) |

> A pergunta 4 do Treinamento 1 (ativos no **fim de cada mês**) **não** é respondível por esta Metric View, que é foto atual. Um bom agent explica a limitação em vez de inventar um número. Teste isso também.

## 5. Ciclo de ajuste

1. Rode os benchmarks **sem** instruções → anote a nota.
2. Acrescente as instruções → rode de novo.
3. Acrescente os exemplos de SQL → rode de novo.
4. Leia o SQL das perguntas que falharam e ajuste. Compare as notas: isso é **curadoria**.
