# Configuração do Genie Agent "Cooperados (Treinamento)"

Passo a passo e textos prontos para criar o Genie Agent usado no hands-on. Quem cria precisa de acesso completo ao workspace; os participantes só recebem **CAN RUN**.

## 1. Básico

| Campo | Valor |
|---|---|
| **Título** | Cooperados (Treinamento) |
| **Descrição** | Dados FICTÍCIOS de cooperados, admissões, cartões e carteira de crédito para o treinamento Genie One. Use para praticar perguntas; não use os números para nenhuma finalidade real. |
| **SQL Warehouse** | Serverless dedicado ao treinamento (tamanho Small é suficiente) |
| **Tabelas** | `treinamento.genie_one_ficticio.cooperativas`, `postos_atendimento`, `cooperados`, `cartoes`, `posicao_credito_mensal` |
| **Compartilhamento** | Grupo dos participantes da turma com **CAN RUN** |

## 2. Instruções gerais (copiar e colar)

> As definições abaixo são **propostas** para o treinamento. Substitua pelas definições oficiais da Ailos assim que forem confirmadas (ver [checklist](../instrutor/checklist-preparacao.md)).

```text
Você responde perguntas de usuários de negócio da Ailos, que não conhecem SQL.
Responda sempre em português do Brasil, de forma curta e clara.

CARÁTER EXPLORATÓRIO
- Ao final de toda resposta com números, inclua a frase:
  "Resultado exploratório. Para relatórios, apresentações executivas ou decisões, valide com o time de dados."
- Sempre informe as premissas usadas: período, filtros, definição de negócio e data de referência.

DATAS
- Os dados de cadastro e cartões vão até 28/12/2026. Os dados de crédito são fechamentos mensais; o mais recente é 30/11/2026.
- "Atualmente", "hoje" ou "posição atual" em perguntas de crédito/inadimplência = fechamento mais recente (MAX(data_referencia)). Informe a data usada.
- "Últimos N dias" = contar a partir da última data com dados (28/12/2026), não da data de hoje. Informe a janela usada.
- Se a pergunta não tiver período e o período mudar a resposta, use o mais recente disponível e diga qual foi.

DEFINIÇÕES DE NEGÓCIO
- Cooperado ativo numa data D: data_admissao <= D e (data_desligamento IS NULL ou data_desligamento > D). "Ativo hoje": data_desligamento IS NULL.
- Admitido: conte pela data_admissao. Inclua também quem foi desligado depois, a não ser que o usuário peça só os ainda ativos. Informe essa premissa.
- Inadimplente: cooperado com pelo menos um contrato com dias_atraso > 90 no fechamento considerado.
  Percentual de inadimplência padrão = inadimplentes / cooperados com crédito (tomadores) no mesmo fechamento.
  Se o usuário pedir "sobre a base", use cooperados ativos no fechamento como denominador. Sempre diga qual denominador usou.
- Cartão ativo: situacao_cartao = 'Ativo'. Cartões bloqueados não são ativos.
- Cooperativa: filtre por nome_cooperativa (tabela cooperativas). Se o nome não bater exatamente, mostre as opções existentes.
- Posto de atendimento (PA) = agência.

FORMATO
- Para séries mensais, ordene por mês e ofereça gráfico de linha.
- Para comparações entre cooperativas, ordene do maior para o menor.
- Percentuais com 1 ou 2 casas decimais; valores em R$ com separador de milhar.
```

## 3. Sinônimos (column/value synonyms)

| Coluna | Sinônimos |
|---|---|
| `cooperados.data_admissao` | entrada, associação, data de adesão |
| `cooperados.data_desligamento` | saída, desligamento, demissão do quadro |
| `postos_atendimento.nome_posto` | agência, PA, ponto de atendimento |
| `posicao_credito_mensal.dias_atraso` | atraso, dias em atraso, vencido |
| `posicao_credito_mensal.saldo_devedor` | carteira, saldo, exposição |
| `cooperados.tipo_pessoa` | PF, PJ, pessoa física, pessoa jurídica, empresa |

## 4. Relacionamentos (joins)

As chaves primárias e estrangeiras já estão declaradas no [`01_criar_tabelas.sql`](01_criar_tabelas.sql), e o Genie as usa automaticamente. Se precisar declarar na UI:

- `cooperados.id_cooperativa = cooperativas.id_cooperativa`
- `cooperados.id_posto = postos_atendimento.id_posto`
- `cartoes.id_cooperado = cooperados.id_cooperado`
- `posicao_credito_mensal.id_cooperado = cooperados.id_cooperado`

## 5. SQL de exemplo (trusted queries)

Use as consultas de [`02_consultas_gabarito.sql`](02_consultas_gabarito.sql), uma por pergunta:

| Pergunta de exemplo | Consulta |
|---|---|
| Quantos cooperados ativos existem por cooperativa? | Demo |
| Quantos cooperados foram admitidos entre agosto e dezembro de 2026 na Cooperativa Vale Verde, por mês? | Missão 1 |
| Qual o percentual de cooperados inadimplentes atualmente? | Missão 2 |
| Dos cooperados admitidos nos últimos 90 dias, quantos possuem cartão ativo? | Missão 3 |
| Qual a evolução da quantidade de cooperados ativos nos últimos 12 meses? | Missão 4 |

## 6. Perguntas sugeridas (aparecem na tela inicial do agent)

- Quantos cooperados ativos existem por cooperativa?
- Quantos cooperados foram admitidos por mês em 2026 na Cooperativa Vale Verde?
- Qual o percentual de inadimplência no último fechamento, por cooperativa?
- Quantos cartões ativos existem por produto?

## 7. Benchmarks

Cadastre as 4 missões e suas variações (do [roteiro](../hands-on/roteiro.md) e do [banco de perguntas](../hands-on/banco-de-perguntas.md)) como benchmarks, com as consultas do gabarito como resposta esperada. Rode os benchmarks:

- depois de criar o agent;
- depois de qualquer mudança nas instruções;
- na véspera de cada turma.

Meta sugerida: todas as 4 missões corretas, e pelo menos 80% do banco de perguntas.
