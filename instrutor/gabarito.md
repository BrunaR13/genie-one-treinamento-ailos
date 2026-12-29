# Gabarito do hands-on (uso do instrutor)

Valores calculados sobre os dados fictícios gerados por [`ambiente/gerar_dados.py`](../ambiente/gerar_dados.py) com a semente padrão (`--seed 42`). Se os dados forem gerados com outra semente, recalcule com as consultas de [`ambiente/02_consultas_gabarito.sql`](../ambiente/02_consultas_gabarito.sql).

**Datas importantes dos dados**
- Último dia com movimento (admissões, cartões): **28/12/2026**
- Fechamentos de crédito: mensais, de **31/12/2025** a **30/11/2026**. O "atual" da inadimplência é **30/11/2026**.

> O objetivo do gabarito **não** é corrigir o participante, e sim explicar por que respostas diferentes aparecem. Quase sempre a diferença está numa premissa (período, definição, base de cálculo).

---

## Demo do Bloco 2

| Pergunta | Resposta |
|---|---|
| Cooperados ativos por cooperativa | Vale Verde 3.108 · Serra Azul 2.344 · Rio Claro 1.823 · Litoral Sul 1.658 · Campos Gerais 1.491 · **Total 10.424** |
| Ativos PF × PJ | PF 8.978 · PJ 1.446 |

## Missão 1: Admissões (Vale Verde, 01/08 a 31/12/2026)

| Mês | Admitidos |
|---|---|
| ago/2026 | 64 |
| set/2026 | 45 |
| out/2026 | 42 |
| nov/2026 | 20 |
| dez/2026 (até 28/12) | 47 |
| **Total** | **218** |

**Variações esperadas**
- **203**: o Genie excluiu quem já foi desligado depois de admitido.
- **188**: considerou só pessoa física.
- Número diferente da Vale Verde: errou a cooperativa (vale mostrar a fonte e o filtro).

## Missão 2: Inadimplência "atual"

Data de referência: **30/11/2026** (último fechamento). Muitos vão esperar "hoje" (29/12), o que já é um ótimo ponto de discussão.

| Definição | Cooperados | % sobre ativos (10.405 em 30/11) | % sobre tomadores (3.615) |
|---|---|---|---|
| Algum contrato com atraso **> 90 dias** | 146 | **1,40%** | **4,04%** |
| Atraso > 15 dias | 525 | 5,05% | 14,52% |
| Qualquer atraso (> 0) | 622 | 5,98% | 17,21% |

- **Por saldo:** saldo com atraso > 90 dias = R$ 1,34 mi de R$ 44,75 mi → **2,99%** da carteira.
- **Vale Verde (> 90 dias):** 38 cooperados · 1,23% dos ativos · 3,69% dos tomadores.
- **PF × PJ (> 90 dias, % tomadores):** PF 4,10% · PJ 3,67%.

**Evolução (> 90 dias, % tomadores):** dez/25 2,93% · jan 2,83% · fev 3,17% · mar 3,20% · abr 3,11% · mai 3,16% · jun 2,78% · jul 2,87% · ago 3,17% · **set 3,62% · out 3,72% · nov 4,04%**. A piora no 2º semestre foi colocada de propósito nos dados: bom gancho para "levar a hipótese ao analista".

> Definição oficial da Ailos para inadimplente: **a confirmar** (ver [checklist de preparação](checklist-preparacao.md)). A sugestão usada no Genie Agent do treinamento é "atraso acima de 90 dias em pelo menos um contrato, no último fechamento".

## Missão 3: Cartão ativo entre novos cooperados

Janela de 90 dias **até 28/12/2026** (último dia com dados): admitidos de 30/09 a 28/12/2026.

| Definição de "cartão ativo" | Com cartão | % dos 383 admitidos |
|---|---|---|
| Situação do cartão = Ativo | 162 | **42,3%** |
| Situação Ativo **e** transação nos últimos 90 dias | 141 | 36,8% |

Se o Genie contar os 90 dias a partir de **hoje (29/12/2026)**: 379 admitidos, 161 com cartão ativo (42,5%). A diferença é pequena, mas mostra por que a conferência do período importa.

## Missão 4: Evolução de cooperados ativos (fim de cada mês)

| Mês | Ativos | | Mês | Ativos |
|---|---|---|---|---|
| jan/26 | 9.422 | | jul/26 | 10.019 |
| fev/26 | 9.534 | | ago/26 | 10.160 |
| mar/26 | 9.646 | | set/26 | 10.271 |
| abr/26 | 9.758 | | out/26 | 10.378 |
| mai/26 | 9.871 | | nov/26 | 10.405 |
| jun/26 | 9.951 | | dez/26 (até 28) | 10.424 |

Crescimento de ~10,6% no ano, com **desaceleração clara em nov/dez** (+27 e +19, contra ~+110/mês antes).

**Exemplos de hipótese para o analista**
- "A desaceleração de novembro é sazonal ou houve aumento de desligamentos?"
- "A queda nas admissões da Vale Verde em novembro (20, contra 40–60 nos outros meses) aparece também nas outras cooperativas?"

## Desafios extras

| Desafio | Resposta |
|---|---|
| Top 5 postos Vale Verde, admissões 2026 | PA 07 - Joinville 67 · PA 08 - Joinville 58 · PA 09 - Chapecó 56 · PA 02 - Blumenau 54 · PA 04 - Chapecó 51 |
| Cartões bloqueados por cooperativa (% do total de cartões) | Serra Azul 207 (9,8%) · Rio Claro 149 (9,0%) · Litoral Sul 132 (8,8%) · Vale Verde 238 (8,7%) · Campos Gerais 108 (8,4%) |
| Inadimplência PF × PJ (> 90 dias, 30/11/2026) | PF 4,10% (128/3.124) · PJ 3,67% (18/491) |
| Saldo devedor mensal 2026 (R$ mi) | dez/25 30,7 · jan 31,1 · fev 31,9 · mar 32,8 · abr 33,7 · mai 35,2 · jun 36,4 · jul 37,8 · ago 39,4 · set 40,8 · out 43,1 · nov 44,8 |
