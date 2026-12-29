# Lab 5 · Lakeflow Designer com tabelas governadas

**Objetivo:** reconstruir no Designer a **base consolidada de cooperados** (uma linha por cooperado, com status do cartão e do crédito) a partir de tabelas que **já estão no Unity Catalog**, e usá-la como fonte da Metric View do Lab 3.

> 🚫 Não use a opção de iniciar um visual data prep **importando arquivos** (CSV, JSON, Excel, PDF). Pelas regras da Ailos, ela está fora do escopo.

**Resultado esperado:** `treinamento.ws3_sandbox.base_cooperados_<iniciais>`, igual a `treinamento.genie_one_ficticio.base_cooperados_ref` (12.000 linhas · 10.424 ativos · 5.489 ativos com cartão ativo · 3.615 tomadores · 146 inadimplentes).

## Parte A · Construir (25 min)

| Passo | Operador | Configuração |
|---|---|---|
| 1 | **Fonte** | `genie_one_ficticio.cooperados` |
| 2 | **Fonte** + **Join** (inner) | `cooperativas` por `id_cooperativa` → manter `nome_cooperativa` |
| 3 | **Fonte** + **Join** (left) | `postos_atendimento` por `id_posto` → manter `nome_posto` |
| 4 | **Fonte** + **Agregar** | `cartoes` agrupado por `id_cooperado`: `qtd_cartoes = COUNT(*)`, `qtd_cartoes_ativos = COUNT_IF(situacao_cartao = 'Ativo')` |
| 5 | **Join** (left) | resultado do passo 4 por `id_cooperado` |
| 6 | **Fonte** + **Filtro** + **Agregar** | `posicao_credito_mensal` com `data_referencia = DATE'2026-11-30'` (último fechamento), agrupado por `id_cooperado`: `saldo_devedor = SUM`, `max_dias_atraso = MAX(dias_atraso)` |
| 7 | **Join** (left) | resultado do passo 6 por `id_cooperado` |
| 8 | **Transformar** (colunas calculadas) | `ativo = data_desligamento IS NULL` · `tem_cartao_ativo = COALESCE(qtd_cartoes_ativos,0) > 0` · `tomador_credito = saldo_devedor IS NOT NULL` · `inadimplente = COALESCE(max_dias_atraso,0) > 90` · preencher nulos com 0 |
| 9 | **Saída** | `treinamento.ws3_sandbox.base_cooperados_<iniciais>` |

**Use o Genie Code dentro do Designer** no passo 8, por exemplo:
> Crie as colunas ativo, tem_cartao_ativo, tomador_credito e inadimplente conforme as definições: ativo quando data_desligamento é nula; inadimplente quando max_dias_atraso > 90; preencha nulos numéricos com 0.

**Pré-visualize** cada passo antes de seguir. Perguntas para conferir:
- Depois do passo 5, o número de linhas continua 12.000? (Se aumentou, o JOIN duplicou: você juntou `cartoes` sem agregar antes.)
- No passo 6, por que filtrar o fechamento **antes** de agregar?

> 💡 Para fixar a data, o instrutor pode mostrar como substituir `DATE'2026-11-30'` por uma etapa que calcula `MAX(data_referencia)`.

## Parte B · Levar para produção (15 min)

1. **Código gerado:** abra a visão de código e leia o que o Designer gerou.
2. **Git:** versione o fluxo na pasta Git do treinamento `[repo Git do treinamento]`.
3. **Job:** agende o fluxo para rodar diariamente (desative ou apague o agendamento no fim da sessão).
4. **Fechar o ciclo:** troque a `source` da sua Metric View do Lab 3:
   ```sql
   -- source: treinamento.genie_one_ficticio.base_cooperados_ref
   source: treinamento.ws3_sandbox.base_cooperados_<iniciais>
   ```
   Rode os benchmarks do seu Genie Agent de novo. Continuam 4 de 4?

## Conferência

```sql
SELECT 'minha' AS versao, COUNT(*) AS linhas, COUNT_IF(ativo) AS ativos,
       COUNT_IF(ativo AND tem_cartao_ativo) AS ativos_cartao, COUNT_IF(tomador_credito) AS tomadores,
       COUNT_IF(inadimplente) AS inadimplentes
FROM treinamento.ws3_sandbox.base_cooperados_<iniciais>
UNION ALL
SELECT 'referência', COUNT(*), COUNT_IF(ativo), COUNT_IF(ativo AND tem_cartao_ativo),
       COUNT_IF(tomador_credito), COUNT_IF(inadimplente)
FROM treinamento.genie_one_ficticio.base_cooperados_ref;
```

## Discussão: Designer, notebook ou pipeline declarativo?

| Ferramenta | Quando usar |
|---|---|
| **Lakeflow Designer** | Preparação de dados governados em canvas; analistas que preferem o visual; vira código, Git e job |
| **Notebook** | Exploração, ciência de dados, lógica em Python/PySpark, prototipação |
| **Pipeline declarativo** | Produção com dependências entre tabelas, expectations de qualidade, cargas incrementais e streaming |
