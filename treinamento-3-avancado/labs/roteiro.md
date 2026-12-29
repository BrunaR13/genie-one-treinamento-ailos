# Roteiro dos labs: Treinamento 3 · Avançado

**Público:** analistas, engenheiros e cientistas de dados que constroem no workspace · **Duração:** 4h · **Acesso:** Workspace access

> ### ⚠️ Regras do ambiente (valem para todos os labs)
> 1. **No Databricks, só dados anonimizados.** Nada de outro ambiente, ferramenta ou base fora dos critérios de anonimização da Ailos.
> 2. **Sem upload de arquivos com dados reais**: planilhas, CSV, PDFs, extrações de outros sistemas.
> 3. **Sem conectar fontes ou ferramentas externas** por conta própria. Novas integrações passam pelo processo oficial.
> 4. **No treinamento, só dados fictícios.**
> 5. **Na dúvida, pergunte** ao time de plataforma/governança antes de trazer qualquer dado.

**Onde ler:** `treinamento.genie_one_ficticio` · **Onde criar:** `treinamento.ws3_sandbox`, sempre com o sufixo das suas iniciais (ex.: `mv_indicadores_brr`) · **Pasta:** `/Workspace/Shared/Treinamento-WS3/<seu nome>`

- [Lab 1 · Genie One completo (35 min)](#lab-1--genie-one-completo-35-min)
- [Lab 2 · Genie Code (45 min)](#lab-2--genie-code-para-desenvolvimento-e-análise-45-min)
- [Lab 3 · Camada semântica e consumo (45 min)](#lab-3--camada-semântica-e-consumo-45-min)
- [Lab 4 · AI Functions em escala (30 min)](#lab-4--ai-functions-em-escala-30-min)
- [Lab 5 · Lakeflow Designer (40 min)](#lab-5--lakeflow-designer-com-tabelas-governadas-40-min)

---

## Lab 1 · Genie One completo (35 min)

### Parte A · Perguntar e conferir (10 min)

No Genie Agent **Cooperados (Treinamento)**, faça as 4 perguntas do Treinamento 1. Para cada uma, abra as **fontes citadas** e o **SQL gerado**.

| # | Pergunta | Confira |
|---|---|---|
| 1 | Quantos cooperados foram admitidos entre agosto e dezembro de 2026 na Cooperativa Vale Verde? Mostre por mês. | Período, cooperativa, desligados incluídos? |
| 2 | Qual o percentual de cooperados inadimplentes atualmente? | Data de referência, definição, denominador |
| 3 | Dos cooperados admitidos nos últimos 90 dias, quantos possuem cartão ativo? E qual o percentual? | Como contou os 90 dias? Grão do JOIN? |
| 4 | Mostre em gráfico de linha os cooperados ativos no fim de cada mês de 2026. | Foto atual × histórico |

> Lembre: vocês são quem **valida** as hipóteses dos usuários de negócio. A resposta do Genie One é exploratória.

### Parte B · Skills e agendamentos (15 min)

1. **Crie uma skill pessoal**, por exemplo um padrão de resposta por cooperativa:
   - nome: `resumo-cooperativa`
   - instrução: *"Quando eu pedir um resumo de uma cooperativa, mostre: cooperados ativos, admissões do mês corrente e do anterior, % de inadimplência no último fechamento e % de cooperados ativos com cartão ativo. Informe as datas de referência e termine com o aviso de caráter exploratório."*
2. Chame com **`/resumo-cooperativa Cooperativa Serra Azul`**.
3. **Compartilhe** a skill com o grupo da turma e **instale** uma skill compartilhada por um colega (ou a `/explorar-cooperados`).
4. **Crie um agendamento**: *"Toda segunda-feira às 8h, me mostre quantos cooperados foram admitidos na semana anterior em cada cooperativa, comparando com a semana anterior a ela."* Clique em **rodar agora**.

> 💬 Discussão: o resultado agendado chega por e-mail com PDF. Ele **continua sendo exploratório**.

### Parte C · Execução de código no Genie One (10 min)

Com workspace access, o Genie One também **executa código**. Os perfis Consumer e Databricks SQL conversam com o Genie One, mas não executam código.

> *"Com base nos cooperados ativos no fim de cada mês de 2026, faça uma projeção simples para janeiro a março de 2027. Explique o método e mostre a incerteza."*

- Qual método ele usou? Compare com o colega.
- Peça o mesmo usando só os **últimos 3 meses**. A projeção muda muito?

---

## Lab 2 · Genie Code para desenvolvimento e análise (45 min)

O Genie Code planeja, gera e executa código, lê os resultados e corrige erros, **sempre com as suas permissões**.
**No treinamento, use aprovação manual de cada ação.**

### Parte A · Do pedido ao notebook (15 min)

1. Crie um notebook vazio (serverless) na sua pasta.
2. No Genie Code:
   > Faça uma análise exploratória de @treinamento.genie_one_ficticio.cooperados: distribuição por cooperativa, tipo de pessoa e ano de admissão, e taxa de desligamento por cooperativa. Use PySpark e mostre gráficos.
3. Leia o **plano**, responda às perguntas de esclarecimento e **aprove ou rejeite** cada passo.

### Parte B · Produtividade no dia a dia (15 min)

1. Importe o notebook **`lab2_analise_admissoes_com_erros`** (pasta compartilhada do treinamento).
2. Rode tudo. Quando der erro: *"diagnostique e corrija este erro"*.
3. Com o notebook rodando: *"o número de cooperados ativos faz sentido? Revise a lógica deste notebook."* Há **mais dois erros**, que não quebram a execução.
   - Referência: **10.424** ativos hoje · **1.653** admissões em 2026.
4. *"Converta a célula 2 para SQL"* e o contrário: *"converta esta consulta para PySpark"*.
5. *"Crie um gráfico de linha das admissões mensais por cooperativa e interprete em 3 frases."*
6. No **SQL Editor**, peça ao Genie Code para escrever e explicar a consulta de inadimplência por cooperativa.

### Parte C · Padronizar e automatizar o trabalho do time (15 min)

Veja os exemplos em [`../genie-code/`](../genie-code/):

| Recurso | Exemplo | Arquivo |
|---|---|---|
| **Instruções** | Convenções de código e nomes da Ailos | [instrucoes-exemplo.md](../genie-code/instrucoes-exemplo.md) |
| **Skill** | Padrão de análise de carteira | [skill-analise-carteira/SKILL.md](../genie-code/skill-analise-carteira/SKILL.md) |
| **Agendamentos** | Checagem diária de jobs; qualidade de dados | [agendamentos-exemplo.md](../genie-code/agendamentos-exemplo.md) |

1. Cole as instruções de exemplo nas **suas instruções do Genie Code** e repita um pedido da Parte A. O código mudou?
2. Crie a skill de análise de carteira e chame-a num notebook.
3. Crie o agendamento de **qualidade de dados** sobre uma tabela do sandbox.

> 💬 Discussão: quais padrões e rotinas da Ailos valeria registrar como instruções, skills ou agendamentos?

---

## Lab 3 · Camada semântica e consumo (45 min)

O conteúdo do Treinamento 2, **agora com criação**. Vocês vão construir e sustentar o que os usuários dos Treinamentos 1 e 2 consomem.

### Parte A · Metric View (10 min)

Crie `treinamento.ws3_sandbox.mv_indicadores_<iniciais>` sobre `treinamento.genie_one_ficticio.base_cooperados_ref` (uma linha por cooperado), com as medidas:

| Medida | Definição |
|---|---|
| `cooperados_ativos` | `COUNT(1) FILTER (WHERE ativo)` |
| `admissoes` | `COUNT(1)` (filtre por `data_admissao`) |
| `cooperados_com_cartao_ativo` / `pct_cartao_ativo` | ativos com `tem_cartao_ativo` / ativos |
| `tomadores` / `inadimplentes` / `pct_inadimplencia` | `tomador_credito`, `inadimplente`, razão entre eles |

Esqueleto:

```sql
CREATE OR REPLACE VIEW treinamento.ws3_sandbox.mv_indicadores_<iniciais>
WITH METRICS LANGUAGE YAML AS $$
  version: 1.1
  source: treinamento.genie_one_ficticio.base_cooperados_ref
  dimensions:
    - name: cooperativa
      expr: nome_cooperativa
    - name: mes_admissao
      expr: "DATE_TRUNC('MONTH', data_admissao)"
    # ... complete
  measures:
    - name: cooperados_ativos
      expr: COUNT(1) FILTER (WHERE ativo)
    # ... complete
$$;
```

Consulte e **compare com uma consulta "na mão"**. Esperado: **10.424** ativos · **52,66%** com cartão ativo · **4,04%** de inadimplência.

> **Mensagem-chave:** definição única = mesma resposta no SQL, no dashboard e no Genie.

### Parte B · Genie Agent bem curado (15 min)

1. Crie um Genie Agent **`Indicadores <iniciais>`** sobre a sua Metric View.
2. Cole as **instruções** e os **exemplos de SQL** de [`../genie-agent/curadoria.md`](../genie-agent/curadoria.md).
3. Teste as **4 perguntas** do Lab 1, leia o SQL gerado e ajuste as instruções.
4. Cadastre as perguntas como **benchmarks** e rode. Meta: 4 de 4.

### Parte C · Dashboard AI/BI e alerta (15 min)

1. Crie um dashboard sobre a sua Metric View: **evolução de admissões**, **admissões por cooperativa**, **inadimplência por cooperativa**, **% com cartão ativo**.
2. **Publique** e abra como um usuário Consumer veria (só visualização e execução).
3. Crie um **alerta**: inadimplência acima de **4%**. Com os dados atuais (4,04%), ele dispara.

### Parte D · Skill compartilhada para o Genie One (5 min)

Demonstração do instrutor: a skill [`/explorar-cooperados`](../../ambiente/skill-explorar-cooperados/SKILL.md) do Treinamento 1, com definições, formato de resposta e aviso de caráter exploratório. **Vocês serão os donos dela.**

---

## Lab 4 · AI Functions em escala (30 min)

Use o notebook **`lab4_ai_functions_em_escala`** (serverless ou **DBR 17.3+**).

1. Revisão rápida: `ai_classify`, `ai_extract`, `ai_summarize`, `ai_query` (SQL, com `LIMIT`).
2. O mesmo em **PySpark** com `F.expr(...)`.
3. **Meça a qualidade** em `atendimentos_rotulados` (60 linhas com o motivo correto): acurácia da IA × do atendente (**88,3%**).
4. **Processe só o necessário**: reclassifique apenas os 42 atendimentos marcados como "Outros" e grave **uma vez** no sandbox.
5. `ai_query` para um caso sem função pronta (sugestão de próxima ação).

> ⚠️ **Ponto de atenção:** as AI Functions deixam de funcionar em runtimes anteriores ao **DBR 17.3** a partir de **15/01/2027**. Bom momento para revisar os workloads que usam `ai_classify`.

---

## Lab 5 · Lakeflow Designer com tabelas governadas (40 min)

Roteiro detalhado: [`../designer/roteiro-lab5.md`](../designer/roteiro-lab5.md).

### Parte A · Construir (25 min)
1. Crie um visual data prep **a partir de tabelas fictícias que já estão no Unity Catalog**.
2. Monte a **base consolidada de cooperados** com status do cartão e do crédito: filtros, joins, agregações.
3. Use o **Genie Code dentro do Designer** para gerar ou ajustar uma transformação.
4. **Pré-visualize** cada passo.

### Parte B · Levar para produção (15 min)
1. Veja o **código gerado** e versione em **Git**.
2. **Agende** o fluxo como job.
3. Troque a fonte da sua Metric View (Lab 3) pela **sua tabela**. Os números continuam os mesmos?
4. 💬 Quando usar Designer, notebook ou pipeline declarativo?

> 🚫 **Fora do escopo:** iniciar um visual data prep **importando arquivos** (CSV, JSON, Excel, PDF). Pelas regras da Ailos, não será usado.
