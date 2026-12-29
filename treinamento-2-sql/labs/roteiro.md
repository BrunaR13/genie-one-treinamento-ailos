# Roteiro dos labs: Genie One + SQL

**Treinamento 2** · analistas e usuários com SQL · 3h15 · Consumer + Databricks SQL access

> Todos os dados são **fictícios**: as mesmas cooperativas do Treinamento 1 (Vale Verde, Serra Azul, Rio Claro, Litoral Sul, Campos Gerais) e textos de atendimento inventados.
> Catálogo e schema: **`treinamento.genie_one_ficticio`** · Warehouse: **`[warehouse do treinamento]`**

- [Lab 1 · Entendendo a estrutura dos dados (40 min)](#lab-1--entendendo-a-estrutura-dos-dados-40-min)
- [Lab 2 · AI Functions em consultas SQL (35 min)](#lab-2--ai-functions-em-consultas-sql-35-min)
- [Lab 3 · Metric Views e dashboards AI/BI (45 min)](#lab-3--metric-views-e-dashboards-aibi-45-min)
- [Lab 4 · Do Genie One ao SQL (30 min)](#lab-4--do-genie-one-ao-sql-30-min)
- [Checklist do analista](#checklist-do-analista)

---

## Lab 1 · Entendendo a estrutura dos dados (40 min)

### Parte A · Navegar e entender (15 min)

No **Catalog Explorer**, abra `treinamento` → `genie_one_ficticio`.

1. Localize as 6 tabelas: `cooperativas`, `postos_atendimento`, `cooperados`, `cartoes`, `posicao_credito_mensal`, `atendimentos`.
2. Leia a descrição de cada tabela e das colunas principais.
3. Identifique as **chaves** e como as tabelas se ligam:

   | Tabela | Chave primária | Liga com |
   |---|---|---|
   | cooperados | | |
   | cartoes | | |
   | posicao_credito_mensal | | |

4. Abra a aba de **amostra** e de **detalhes** de `posicao_credito_mensal`.
   - Quantas linhas existem para um mesmo `id_contrato`? Por quê?
   - Qual é a data de referência mais recente?

**Para discutir**
- Quais tabelas são de **fato** (eventos, medidas) e quais são de **dimensão** (quem, onde)?
- `posicao_credito_mensal` é uma **foto mensal**. O que significa "inadimplência atual"?
- `cooperados.situacao_cadastral` mostra a situação **de hoje**. Como saber quantos eram ativos em março?

### Parte B · Consultas progressivas no SQL Editor (25 min)

As consultas reaproveitam as 4 perguntas do Treinamento 1, agora em SQL. Comece com:

```sql
USE treinamento.genie_one_ficticio;
```

> 💡 Em cada passo, use o **Assistant**: *"explique esta consulta"*, *"mostre por cooperativa"*, *"por que deu erro?"*. Confira sempre o que ele sugere.

**1 · SELECT com filtros**: cooperados admitidos entre 01/08/2026 e 31/12/2026 na Cooperativa Vale Verde.

```sql
SELECT p.id_cooperado, p.tipo_pessoa, p.data_admissao
FROM cooperados p
JOIN cooperativas c ON c.id_cooperativa = p.id_cooperativa
WHERE c.nome_cooperativa = '__________'
  AND p.data_admissao BETWEEN DATE'____-__-__' AND DATE'____-__-__';
```
Quantas linhas? `______`

**2 · GROUP BY**: admissões por mês e por cooperativa em 2026.

```sql
SELECT date_trunc('MONTH', p.data_admissao) AS mes,
       c.nome_cooperativa,
       COUNT(*) AS admissoes
FROM cooperados p
JOIN cooperativas c ON c.id_cooperativa = p.id_cooperativa
WHERE __________
GROUP BY ALL
ORDER BY mes;
```
Qual cooperativa mais admitiu em 2026? `______`

**3 · JOIN**: dos cooperados admitidos nos últimos 90 dias (até a última data com dados), quantos têm cartão ativo?

```sql
WITH novos AS (
  SELECT id_cooperado
  FROM cooperados
  WHERE data_admissao > date_sub((SELECT MAX(data_admissao) FROM cooperados), 90)
)
SELECT COUNT(DISTINCT n.id_cooperado) AS admitidos_90d,
       COUNT(DISTINCT CASE WHEN k.situacao_cartao = '______' THEN n.id_cooperado END) AS com_cartao_ativo
FROM novos n
LEFT JOIN cartoes k ON k.id_cooperado = n.id_cooperado;
```
> ⚠️ Teste trocar `COUNT(DISTINCT ...)` por `COUNT(*)`. O número muda? Por quê?

**4 · Percentuais**: percentual de inadimplentes (atraso > 90 dias) por cooperativa, no último fechamento.

Dicas:
- filtre `data_referencia` pelo **último fechamento**;
- um cooperado pode ter mais de um contrato: agregue **por cooperado** antes de contar;
- `COUNT_IF(condição)` conta só as linhas que atendem à condição.

Qual o denominador que você usou: tomadores de crédito ou todos os cooperados ativos? `______`

**5 · Série temporal**: cooperados ativos no fim de cada mês de 2026.

```sql
WITH meses AS (
  SELECT last_day(m) AS fim_mes
  FROM (SELECT explode(sequence(DATE'2026-01-01', DATE'2026-12-01', INTERVAL 1 MONTH)) AS m)
)
SELECT m.fim_mes, COUNT(p.id_cooperado) AS cooperados_ativos
FROM meses m
LEFT JOIN cooperados p
  ON p.data_admissao <= m.fim_mes
 AND (__________)            -- não desligado até o fim do mês
GROUP BY m.fim_mes
ORDER BY m.fim_mes;
```
> Por que não dá para usar só `situacao_cadastral = 'Ativo'` aqui?

---

## Lab 2 · AI Functions em consultas SQL (35 min)

As AI Functions chamam um modelo de IA **dentro do SQL**. Fazem sentido quando a informação está em **texto livre**.

> ⚠️ **Boas práticas**
> - Sempre teste com **`LIMIT`**: cada linha é uma chamada de IA (custo e tempo).
> - **Confira uma amostra** do resultado.
> - Resultado de IA **não é dado oficial** sem validação.

**1 · Conheça os dados**

```sql
SELECT * FROM atendimentos LIMIT 10;
```
A coluna `motivo_registrado` é o que o atendente marcou. Ela pode estar genérica ("Outros") ou errada.

**2 · Classifique o motivo com `ai_classify`**

```sql
SELECT id_atendimento, motivo_registrado, texto_atendimento,
       ai_classify(texto_atendimento,
                   '["Cartão","Crédito","Conta corrente","PIX","Atendimento"]',
                   map('version', '2.0')):response[0]::STRING AS motivo_ia
FROM atendimentos
LIMIT 20;
```

**3 · Confira**: o instrutor já classificou as 400 linhas na tabela `atendimentos_classificados`. Onde a IA e o atendente discordam?

```sql
SELECT motivo_registrado, motivo_ia, COUNT(*) AS qtd
FROM atendimentos_classificados
GROUP BY ALL
ORDER BY motivo_registrado, qtd DESC;
```
- Os "Outros" do atendente viraram o quê?
- Leia 3 casos de discordância. Quem acertou, o atendente ou a IA?

**4 · Extraia produto, valor e data com `ai_extract`**

```sql
SELECT id_atendimento, texto_atendimento,
       ex:response:produto::STRING AS produto,
       ex:response:valor::DOUBLE   AS valor,
       ex:response:data::STRING    AS data_mencionada
FROM (
  SELECT *, ai_extract(texto_atendimento,
           '{"produto":{"type":"string"},"valor":{"type":"number"},"data":{"type":"string"}}',
           map('version', '2.0')) AS ex
  FROM atendimentos
  LIMIT 10
);
```
- O valor veio certo? E quando o texto não cita valor?

**5 · (Extra)** Usando `atendimentos_classificados`, qual o motivo mais frequente em cada cooperativa? (Dica: JOIN com `cooperados` e `cooperativas`.)

---

## Lab 3 · Metric Views e dashboards AI/BI (45 min)

### Parte A · Consultar Metric Views (20 min)

Duas Metric Views prontas:

| Metric View | O que tem | Medidas |
|---|---|---|
| `mv_cooperados` | Foto **atual** do cadastro | `admissoes`, `cooperados_ativos_hoje`, `desligados` |
| `mv_credito` | Foto **mensal** da carteira | `tomadores`, `inadimplentes`, `pct_inadimplencia`, `contratos`, `saldo_devedor`, `saldo_inadimplente`, `pct_saldo_inadimplente` |

Medidas são lidas com `MEASURE()` e agrupadas com `GROUP BY ALL`:

```sql
SELECT cooperativa,
       MEASURE(tomadores)         AS tomadores,
       MEASURE(inadimplentes)     AS inadimplentes,
       MEASURE(pct_inadimplencia) AS pct
FROM mv_credito
WHERE data_referencia = DATE'2026-11-30'
GROUP BY ALL
ORDER BY pct DESC;
```

**Exercícios**

1. Refaça as consultas **1, 2 e 4** do Lab 1 usando as Metric Views. **Os números batem? Por quê?**
2. Tente a consulta **5** (ativos no fim de cada mês) na `mv_cooperados`. Dá? Por quê?
3. Rode sem filtro:
   ```sql
   SELECT MEASURE(saldo_devedor) FROM mv_credito;
   ```
   O número faz sentido? Compare com o mesmo cálculo filtrando `data_referencia = DATE'2026-11-30'`.

> **Mensagem-chave:** a Metric View é a fonte preferencial para métricas de negócio, porque a definição é **única**.

### Parte B · Visualizações e dashboards (25 min)

1. **No SQL Editor**, a partir de um resultado, crie visualizações:
   - **barras**: % de inadimplência por cooperativa (consulta acima);
   - **linha**: evolução mensal da inadimplência:
     ```sql
     SELECT data_referencia, MEASURE(pct_inadimplencia) AS pct
     FROM mv_credito GROUP BY ALL ORDER BY data_referencia;
     ```
2. **Explore o dashboard publicado** `Indicadores de Cooperados (Treinamento)`:
   - use os filtros de cooperativa e período;
   - clique num gráfico e veja os outros reagirem;
   - faça uma pergunta ao Genie a partir do dashboard.
3. **Acompanhe a demo do instrutor**: como o dashboard é construído (datasets, widgets, filtros, publicação).

---

## Lab 4 · Do Genie One ao SQL (30 min)

O usuário de negócio levanta a hipótese no Genie One; **o analista confere**.

1. No **Genie One**, abra o Genie Agent indicado pelo instrutor e pergunte:
   > Qual o percentual de cooperados inadimplentes?
2. Abra o **SQL gerado** e anote:

   | Item | O que o Genie usou |
   |---|---|
   | Tabelas | |
   | Filtros | |
   | Período / data de referência | |
   | Definição de inadimplente | |
   | Denominador | |

3. Rode a mesma lógica no **SQL Editor** e compare com a `mv_credito` ou com a consulta 4 do Lab 1.
4. Encontre a **divergência proposital** preparada pelo instrutor e explique a diferença usando o checklist abaixo.
5. Acompanhe a demo: **por dentro de um Genie Agent** (instruções, definições, exemplos de SQL).

---

## Checklist do analista

Para validar uma resposta do Genie One:

- [ ] As **tabelas** usadas são as corretas e as oficiais?
- [ ] **Filtros e período** batem com a pergunta? (data de referência!)
- [ ] A **definição de negócio** é a oficial (ou a da Metric View)?
- [ ] Há **duplicidade** por causa de JOIN?
- [ ] O resultado **confere** com uma fonte já validada?

**Fluxo:** explorar (Genie One) → entender (Catalog Explorer) → consultar e validar (SQL) → usar a métrica oficial (Metric View).
