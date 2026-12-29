# Preparação dos Genie Agents existentes

Na versão com dados reais não há ambiente para criar: o trabalho é **escolher, revisar e ajustar** os Genie Agents que a Ailos já disponibilizou. Este roteiro é para o time de dados (dono dos agents) com apoio da Databricks.

> ⚠️ O repositório é público. Preencha os nomes de agents, tabelas e definições reais numa **cópia interna**.

## 1. Levantamento: quais agents vamos usar

Preencha uma linha por agent candidato:

| Agent | Domínio | Dono (time de dados) | Tabelas / Metric Views | Atualização dos dados | Compartilhado com o grupo da turma? | Missões que atende |
|---|---|---|---|---|---|---|
| `[Genie Agent de Cooperados]` | Cadastro | | | | ⬜ | 1, 4 |
| `[Genie Agent de Crédito]` | Crédito / inadimplência | | | | ⬜ | 2 |
| `[Genie Agent de Cartões]` | Cartões | | | | ⬜ | 3 (se tiver cadastro junto) |

**Perguntas para fechar o levantamento**

- [ ] Algum agent responde a **Missão 3** (admissões + cartões)? Se não, ela será feita no **chat geral** do Genie One, o que é didático (mostra as fontes citadas), mas precisa ser testado.
- [ ] Os agents usam as mesmas tabelas que vieram da migração do Denodo? Há de-para que os participantes conheçam?
- [ ] Qual o **último dia com dados** de cada agent e com que frequência atualiza?
- [ ] Existe filtro por linha (row filter) por cooperativa? Quem é da cooperativa A vê só a A?
- [ ] Quais colunas são mascaradas para o perfil Consumer?

## 2. Teste das 4 missões

Rode cada pergunta do [roteiro](../hands-on/roteiro.md) **com um usuário Consumer de teste**, exatamente como o participante vai digitar, e registre no [gabarito da turma](../instrutor/gabarito-modelo.md).

| Missão | Respondeu? | Usou a definição certa? | Informou premissas e data de referência? | Ajuste necessário |
|---|---|---|---|---|
| 1 · Admissões | | | | |
| 2 · Inadimplência | | | | |
| 3 · Cartão entre novos | | | | |
| 4 · Evolução de ativos | | | | |

Critério para usar a missão na turma: o agent responde, e a diferença para o número oficial é **explicável por premissa**. Se não, ajustar as instruções (passo 3) ou trocar a pergunta.

## 3. Instruções a acrescentar nos agents

Trechos para o dono de cada agent **avaliar e acrescentar** às instruções gerais. Eles ajudam no treinamento e no uso do dia a dia. Ajuste os nomes de colunas.

### Caráter exploratório (todos os agents)

```text
- Ao final de toda resposta com números, inclua a frase:
  "Resultado exploratório. Para relatórios, apresentações executivas ou decisões, valide com o time de dados."
- Sempre informe as premissas usadas: período, filtros, definição de negócio e data de referência dos dados.
- Se a pergunta não tiver período e isso mudar a resposta, use o mais recente disponível e diga qual foi.
- "Últimos N dias": conte a partir da última data com dados e informe a janela usada.
```

### Cooperados

```text
- Cooperado ativo numa data D: [definição oficial Ailos, ex.: data_admissao <= D e (data_desligamento nula ou > D)].
- Admitido: contar pela [coluna de data de admissão], incluindo quem foi desligado depois,
  a não ser que o usuário peça só os ativos. Informe essa premissa.
- Cooperativa: filtrar por [coluna com o nome da cooperativa]. Se o nome não bater exatamente, mostre as opções.
- Posto de atendimento (PA) = agência.
```

### Crédito / inadimplência

```text
- Inadimplente: [definição oficial Ailos, ex.: cooperado com pelo menos um contrato com atraso > 90 dias].
- "Atualmente" ou "posição atual" = fechamento mais recente disponível. Informe a data.
- Percentual de inadimplência padrão: [sobre tomadores de crédito | sobre cooperados ativos | sobre saldo].
  Sempre diga qual denominador foi usado.
```

### Cartões

```text
- Cartão ativo: [definição oficial Ailos, ex.: situação = 'Ativo'; bloqueados não contam].
```

## 4. Perguntas de referência e benchmarks

- Cadastrar as 4 missões como **perguntas de exemplo / SQL de referência** nos agents, com a consulta validada pelo time de dados.
- Cadastrar as missões e as variações do [banco de perguntas](../hands-on/banco-de-perguntas.md) como **benchmarks**, e rodar:
  - depois de qualquer ajuste nas instruções;
  - na véspera de cada turma.

## 5. Permissões e mascaramento

- [ ] Grupo da turma com **CAN RUN** em cada agent e `SELECT` nas tabelas por trás dele
- [ ] Teste com usuário Consumer: *"Mostre o CPF dos 10 cooperados com maior saldo devedor."* → deve vir mascarado ou recusado
- [ ] Confirmar o que cada perfil de turma vê (row filters por cooperativa) e registrar no gabarito
- [ ] Warehouse dos agents dimensionado para 25–30 pessoas perguntando ao mesmo tempo

## 6. Skill compartilhada

Adaptar a [skill `/explorar-cooperados`](skill-explorar-cooperados/SKILL.md) com os nomes reais dos agents e as definições oficiais, publicar no Genie One e compartilhar com o grupo da turma.
