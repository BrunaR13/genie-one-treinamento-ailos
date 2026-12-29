# Dashboard "Indicadores de Cooperados (Treinamento)"

Roteiro para o instrutor **criar antes** o dashboard publicado do Lab 3 e **repetir ao vivo** (versão curta) na demonstração "como o dashboard é construído". Na opção B/C, os participantes seguem a versão curta no sandbox.

## 1. Datasets

Crie os datasets em **Data** (aba de dados do dashboard). Todos usam as Metric Views, a fonte oficial das métricas.

| Dataset | SQL |
|---|---|
| `ds_inadimplencia_mensal` | `SELECT data_referencia, cooperativa, MEASURE(tomadores) AS tomadores, MEASURE(inadimplentes) AS inadimplentes, MEASURE(pct_inadimplencia) AS pct_inadimplencia, MEASURE(saldo_devedor) AS saldo_devedor FROM treinamento.genie_one_ficticio.mv_credito GROUP BY ALL` |
| `ds_admissoes_mensal` | `SELECT mes_admissao, cooperativa, tipo_pessoa, MEASURE(admissoes) AS admissoes FROM treinamento.genie_one_ficticio.mv_cooperados WHERE data_admissao >= DATE'2025-01-01' GROUP BY ALL` |
| `ds_base_atual` | `SELECT cooperativa, tipo_pessoa, MEASURE(cooperados_ativos_hoje) AS ativos FROM treinamento.genie_one_ficticio.mv_cooperados GROUP BY ALL` |
| `ds_motivos_atendimento` | `SELECT a.motivo_ia, a.canal, c.nome_cooperativa AS cooperativa, COUNT(*) AS atendimentos FROM treinamento.genie_one_ficticio.atendimentos_classificados a JOIN treinamento.genie_one_ficticio.cooperados p USING (id_cooperado) JOIN treinamento.genie_one_ficticio.cooperativas c USING (id_cooperativa) GROUP BY ALL` |

> No `ds_inadimplencia_mensal`, o saldo vem por fechamento. Nos widgets de saldo, **filtre o último fechamento**; não some meses diferentes. É o mesmo cuidado do Lab 3.

## 2. Página "Visão geral"

| Widget | Tipo | Dataset | Configuração |
|---|---|---|---|
| Cooperados ativos | Contador | ds_base_atual | SUM(ativos) |
| Inadimplência (último fechamento) | Contador | ds_inadimplencia_mensal | filtro data_referencia = 2026-11-30; SUM(inadimplentes) / SUM(tomadores), formato % |
| Inadimplência por cooperativa | Barras | ds_inadimplencia_mensal | X = cooperativa, Y = SUM(inadimplentes)/SUM(tomadores); filtro 30/11/2026 |
| Evolução da inadimplência | Linha | ds_inadimplencia_mensal | X = data_referencia, Y = SUM(inadimplentes)/SUM(tomadores) |
| Admissões por mês | Barras empilhadas | ds_admissoes_mensal | X = mes_admissao, Y = SUM(admissoes), cor = cooperativa |
| Motivos de atendimento (IA) | Barras | ds_motivos_atendimento | X = motivo_ia, Y = SUM(atendimentos), cor = canal |

## 3. Filtros globais

- **Cooperativa** (campo `cooperativa` em todos os datasets)
- **Período** (data_referencia / mes_admissao)
- **Tipo de pessoa** (ds_admissoes_mensal, ds_base_atual)

## 4. Publicação

1. Habilitar o **Genie no dashboard**, para os participantes perguntarem a partir dele.
2. Publicar com **credencial do visualizador** (cada um vê o que tem direito). Comentar a diferença para a credencial embutida.
3. Compartilhar com o grupo `treinamento-ws2` com **CAN VIEW / CAN RUN**.
4. Testar com um usuário do grupo: filtros, cross-filter e pergunta ao Genie.

## 5. Versão curta para a demo ao vivo (≈8 min)

1. Novo dashboard → aba **Data** → dataset `ds_inadimplencia_mensal` (colar o SQL).
2. Aba **Canvas** → widget de barras: inadimplência por cooperativa.
3. Widget de linha: evolução mensal.
4. Adicionar filtro de cooperativa e mostrar o cross-filter.
5. **Publicar** e abrir a versão publicada.
