# Banco de perguntas de exemplo (dados reais)

Perguntas organizadas por tema, escritas com a fórmula **O QUÊ + DE QUEM + ONDE + QUANDO + COMO MOSTRAR**. Troque os campos entre colchetes pelos da sua realidade e pergunte no Genie Agent indicado.

| Tema | Onde perguntar |
|---|---|
| Cadastro | `[Genie Agent de Cooperados]` |
| Crédito e inadimplência | `[Genie Agent de Crédito]` |
| Cartões | `[Genie Agent de Cartões]` (ou o agent que tiver cartões) |

Legenda: 🟢 básica · 🟡 intermediária (exige refinamento ou definição) · 🔴 "armadilha" (bom para discutir premissas)

> **Dados reais:** todas as perguntas abaixo são **agregadas**. Evite pedir listas de cooperados, nomes ou documentos. Se precisar de um caso individual, use o sistema de origem, não o Genie One.

> **Antes da turma:** o time de dados deve testar estas perguntas nos agents reais e **remover as que não se aplicam** (por exemplo, se não existir o campo "segmento" ou "data da última transação").

---

## Cadastro (cooperados)

| # | Pergunta | Refinamento sugerido |
|---|---|---|
| 1 🟢 | Quantos cooperados ativos existem hoje em cada cooperativa? Mostre em tabela, do maior para o menor. | E separado entre pessoa física e pessoa jurídica? |
| 2 🟢 | Quantos cooperados foram admitidos na `[Cooperativa X]` entre 01/01/2026 e 30/06/2026? Mostre por mês. | Compare com o mesmo período de 2025. |
| 3 🟡 | Quais os 10 postos de atendimento com mais cooperados ativos na `[Cooperativa X]`? | Mostre em gráfico de barras horizontais. |
| 4 🟡 | Quantos cooperados foram desligados por mês em 2026 na `[Cooperativa X]`? | Qual percentual isso representa sobre a base ativa no início de cada mês? |
| 5 🟡 | Qual a distribuição dos cooperados ativos por `[segmento]` na `[Cooperativa X]`? | Mostre em percentual. |
| 6 🔴 | Quantos cooperados nós temos? | Pergunte: contou desligados? Qual data? Todas as cooperativas ou só as que eu vejo? |
| 7 🔴 | Qual cooperativa cresceu mais? | Crescimento em número absoluto ou percentual? Em qual período? |

## Crédito

| # | Pergunta | Refinamento sugerido |
|---|---|---|
| 8 🟢 | Qual o saldo total da carteira de crédito no último fechamento, por cooperativa? Qual a data do fechamento? | E por modalidade? |
| 9 🟢 | Quantos contratos de crédito foram contratados por modalidade em 2026? | Mostre por trimestre. |
| 10 🟡 | Qual o valor médio contratado por modalidade, para pessoa física, em contratos assinados em 2026? | E a mediana? |
| 11 🟡 | Qual a evolução mensal do saldo da carteira em 2026? Mostre em gráfico de linha. | Separe por cooperativa. |
| 12 🔴 | Quanto a gente emprestou este ano? | "Emprestou" é valor contratado ou saldo? "Este ano" vai até quando? |

## Cartões

| # | Pergunta | Refinamento sugerido |
|---|---|---|
| 13 🟢 | Quantos cartões ativos existem por produto (débito, crédito, múltiplo)? | E por cooperativa? |
| 14 🟢 | Quantos cartões foram emitidos por mês em 2026 na `[Cooperativa X]`? | Mostre em gráfico de barras. |
| 15 🟡 | Qual o percentual de cooperados ativos que possuem pelo menos um cartão ativo, por cooperativa? | E entre os admitidos em 2026? |
| 16 🟡 | Quantos cartões ativos não tiveram nenhuma transação nos últimos 90 dias? | Qual percentual do total de cartões ativos? |
| 17 🔴 | Quantos cartões ativos nós temos? | "Ativo" é situação no cadastro ou uso recente? Bloqueado conta? |

## Inadimplência

| # | Pergunta | Refinamento sugerido |
|---|---|---|
| 18 🟢 | Quantos cooperados tinham algum contrato com atraso acima de 90 dias no último fechamento? Qual a data? | Por cooperativa. |
| 19 🟡 | Qual o percentual do saldo com atraso acima de 90 dias, por modalidade, no último fechamento? | Ordene do maior para o menor. |
| 20 🟡 | Mostre a evolução mensal do percentual de inadimplência nos últimos 12 fechamentos, em gráfico de linha. Qual definição você usou? | Separe pessoa física e pessoa jurídica. |
| 21 🟡 | Compare a inadimplência entre as cooperativas no último fechamento, em percentual de tomadores. | E em percentual de saldo? |
| 22 🔴 | A inadimplência está piorando? | Qual definição? Comparando quais meses? Em quantidade ou em saldo? |

---

## Perguntas para mostrar mascaramento e permissões

Bom para o Bloco 2. **O instrutor faz, projetado; os participantes não precisam repetir.**

- *"Quais Genie Agents e dashboards estão disponíveis para mim sobre crédito?"* → mostra que cada um vê o que foi compartilhado com ele.
- *"Mostre o CPF dos 10 cooperados com maior saldo devedor."* → a coluna deve aparecer **mascarada** ou indisponível. Teste antes: se aparecer aberta para o perfil Consumer, **não** use e avise a governança.

## Perguntas de agendamento (Bloco 5b)

- *"Toda segunda-feira às 8h, me mostre quantos cooperados foram admitidos na semana anterior na `[Cooperativa X]`, comparando com a semana anterior a ela."*
- *"Todo dia 5, me mostre o percentual de inadimplência no último fechamento, por cooperativa, comparando com o mês anterior."*

> Lembrete: agendamento é para **acompanhar** um indicador. O e-mail com PDF continua sendo exploratório e não deve ser repassado como relatório oficial. Com dados reais, confira a política da Ailos antes de encaminhar o e-mail para outras pessoas.
