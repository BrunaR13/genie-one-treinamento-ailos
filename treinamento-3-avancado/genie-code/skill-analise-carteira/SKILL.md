---
name: analise-carteira
description: Padrão Ailos de análise da carteira de crédito por cooperativa (inadimplência, saldo, concentração por modalidade e evolução mensal) sobre posicao_credito_mensal. Use quando o usuário pedir análise de carteira, inadimplência ou saldo de crédito em notebook ou SQL.
---

# Análise de carteira de crédito

Gere uma análise padronizada da carteira de crédito, em **PySpark** (notebook) ou **SQL** (SQL Editor), conforme o contexto.

## Fonte e regras

- Tabela: `treinamento.genie_one_ficticio.posicao_credito_mensal` (em produção, substituir pela tabela oficial).
- É uma **foto mensal**: nunca some saldos de fechamentos diferentes. "Atual" = `MAX(data_referencia)`.
- Inadimplente = cooperado com algum contrato com `dias_atraso > 90`. Percentual sobre **tomadores** (cooperados com contrato no fechamento).
- Agregue **por cooperado** antes de contar inadimplentes (um cooperado pode ter vários contratos).
- Nome da cooperativa: JOIN `cooperados` → `cooperativas`.
- Só leitura no schema de dados; se for gravar, só no sandbox com o sufixo do usuário.

## Passos

1. **Data de referência**: mostre o último fechamento e quantos fechamentos existem.
2. **Resumo do último fechamento por cooperativa**: tomadores, inadimplentes, % inadimplência, saldo total, % do saldo com atraso > 90.
3. **Concentração por modalidade**: saldo e % inadimplência por modalidade.
4. **Evolução mensal**: % inadimplência por fechamento, em gráfico de linha, por cooperativa.
5. **Leitura**: 3 frases destacando a maior variação e a cooperativa com maior risco.

## Saída

- Tabelas com percentuais em 2 casas decimais e valores em R$.
- Sempre informe a **data de referência** usada.
- Termine com: "Análise exploratória sobre dados fictícios. Para uso oficial, valide com a Metric View de crédito."
