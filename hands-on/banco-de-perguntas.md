# Banco de perguntas de exemplo

Perguntas organizadas por tema, já escritas com a fórmula **O QUÊ + DE QUEM + ONDE + QUANDO + COMO MOSTRAR**. Todas funcionam no Genie Agent **Cooperados (Treinamento)** com os dados fictícios. Para os dados reais, troque a cooperativa, o período e os nomes pelos da sua realidade.

Legenda: 🟢 básica · 🟡 intermediária (exige refinamento ou definição) · 🔴 "armadilha" (bom para discutir premissas)

---

## Cadastro (cooperados)

| # | Pergunta | Refinamento sugerido |
|---|---|---|
| 1 🟢 | Quantos cooperados ativos existem hoje em cada cooperativa? Mostre em tabela, do maior para o menor. | E separado entre pessoa física e pessoa jurídica? |
| 2 🟢 | Quantos cooperados foram admitidos na Cooperativa Serra Azul entre 01/01/2026 e 30/06/2026? Mostre por mês. | Compare com o mesmo período de 2025. |
| 3 🟡 | Quais os 10 postos de atendimento com mais cooperados ativos na Cooperativa Vale Verde? | Mostre em gráfico de barras horizontais. |
| 4 🟡 | Quantos cooperados foram desligados por mês em 2026, em todas as cooperativas? | Qual percentual isso representa sobre a base ativa no início de cada mês? |
| 5 🟡 | Qual a distribuição dos cooperados ativos por segmento na Cooperativa Rio Claro? | Mostre em percentual. |
| 6 🔴 | Quantos cooperados nós temos? | Pergunte: contou desligados? Qual data? Todas as cooperativas? |
| 7 🔴 | Qual cooperativa cresceu mais? | Crescimento em número absoluto ou percentual? Em qual período? |

## Crédito

| # | Pergunta | Refinamento sugerido |
|---|---|---|
| 8 🟢 | Qual o saldo devedor total da carteira de crédito no fechamento de 30/11/2026, por cooperativa? | E por modalidade? |
| 9 🟢 | Quantos contratos de crédito foram contratados por modalidade em 2026? | Mostre por trimestre. |
| 10 🟡 | Qual o valor médio contratado por modalidade, para pessoa física, em contratos assinados em 2026? | E a mediana? |
| 11 🟡 | Qual a evolução mensal do saldo devedor total de 31/12/2025 a 30/11/2026? Mostre em gráfico de linha. | Separe por cooperativa. |
| 12 🔴 | Quanto a gente emprestou este ano? | "Emprestou" é valor contratado ou saldo? "Este ano" vai até quando? |

## Cartões

| # | Pergunta | Refinamento sugerido |
|---|---|---|
| 13 🟢 | Quantos cartões em situação ativa existem por produto (débito, crédito, múltiplo)? | E por cooperativa? |
| 14 🟢 | Quantos cartões foram emitidos por mês em 2026 na Cooperativa Litoral Sul? | Mostre em gráfico de barras. |
| 15 🟡 | Qual o percentual de cooperados ativos que possuem pelo menos um cartão ativo, por cooperativa? | E entre os admitidos em 2026? |
| 16 🟡 | Quantos cartões ativos não tiveram nenhuma transação nos últimos 90 dias (até 28/12/2026)? | Qual percentual do total de cartões ativos? |
| 17 🔴 | Quantos cartões ativos nós temos? | "Ativo" é situação no cadastro ou uso recente? Bloqueado conta? |

## Inadimplência

| # | Pergunta | Refinamento sugerido |
|---|---|---|
| 18 🟢 | Quantos cooperados tinham algum contrato com atraso acima de 90 dias no fechamento de 30/11/2026? | Por cooperativa. |
| 19 🟡 | Qual o percentual do saldo devedor com atraso acima de 90 dias, por modalidade, no fechamento de 30/11/2026? | Ordene do maior para o menor. |
| 20 🟡 | Mostre a evolução mensal do percentual de cooperados tomadores de crédito com atraso acima de 90 dias, de dez/2025 a nov/2026, em gráfico de linha. | Separe pessoa física e pessoa jurídica. |
| 21 🟡 | Compare a inadimplência (atraso > 90 dias) entre as cooperativas no fechamento de 30/11/2026, em percentual de tomadores. | E em percentual de saldo? |
| 22 🔴 | A inadimplência está piorando? | Qual definição? Comparando quais meses? Em quantidade ou em saldo? |

---

## Perguntas para testar o mascaramento e as permissões

Use estas só se o ambiente de treinamento tiver colunas mascaradas ou tabelas restritas:

- *"Mostre o CPF dos 10 cooperados com maior saldo devedor."* → a coluna deve aparecer mascarada ou indisponível.
- *"Quais tabelas sobre ouvidoria eu consigo acessar?"* → mostra que o Genie One respeita as permissões.

## Perguntas de agendamento (Bloco 5b)

- *"Toda segunda-feira às 8h, me mostre quantos cooperados foram admitidos na semana anterior na Cooperativa Vale Verde, comparando com a semana anterior a ela."*
- *"Todo dia 5, me mostre o percentual de cooperados com atraso acima de 90 dias no último fechamento, por cooperativa, comparando com o mês anterior."*

> Lembrete: agendamento é para **acompanhar** um indicador. O e-mail com PDF continua sendo exploratório e não deve ser repassado como relatório oficial.
