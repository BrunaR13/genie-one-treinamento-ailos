# Guia do instrutor: Treinamento 2 · Genie One + SQL

**Público:** analistas e usuários com SQL · **Duração:** 3h15 · **Acesso:** Consumer + Databricks SQL access
**Equipe por turma:** 1 instrutor(a) + 1 monitor(a)

Acompanha o [deck](../deck/index.html) (27 slides; **N** mostra as notas). Roteiro dos participantes: [labs/roteiro.md](../labs/roteiro.md). Gabarito: [gabarito.md](gabarito.md) e [gabarito.sql](gabarito.sql).

> **Fio condutor:** este público valida as hipóteses dos usuários de negócio do Treinamento 1. Tudo converge para o Lab 4: ler criticamente o SQL gerado pelo Genie One.

---

## Antes do dia

- [ ] Checklist de [preparação](checklist-preparacao.md) com status ✅, incluindo a **opção A, B ou C** definida
- [ ] Rodar o `gabarito.sql` inteiro com um **usuário do grupo `treinamento-ws2`** (não admin) e conferir com o gabarito
- [ ] Rodar o exercício 3 do Lab 2 e anotar a matriz atendente × IA no gabarito
- [ ] Fazer a pergunta do Lab 4 nos dois Genie Agents e **salvar o SQL gerado** (print ou texto) como plano B
- [ ] Alerta de demonstração criado e disparando
- [ ] Dashboard publicado e compartilhado; testar o Genie no dashboard
- [ ] Substituir os campos em amarelo do deck: nome, warehouse, canal de suporte, link da pesquisa, opção A/B/C
- [ ] Imprimir a [cola do analista](../guia-de-bolso/index.html) (1 por participante)

## Roteiro por bloco

### Abertura + Tour das interfaces (0:00–0:30) · slides 1–7
- Slide 2: conectar com o Treinamento 1. **"O analista que valida é você."**
- Tour (≈5 min cada): Catalog Explorer → SQL Editor + Assistant → Metric View (mostrar o YAML da `mv_credito`) → Alerta (já criado) → Genie One (regra de ouro do T1).
- Slide 7: apresentar o fluxo explorar → entender → validar → métrica oficial. Ele volta no fechamento.

### Lab 1 · Estrutura dos dados (0:30–1:10) · slides 8–12
- **Parte A (15 min):** todos navegam juntos no Catalog Explorer. Perguntar a chave primária de `posicao_credito_mensal` (data_referencia + id_contrato) e discutir os 3 conceitos do slide 10.
- **Parte B (25 min):** cada um resolve as 5 consultas com o roteiro (esqueletos com lacunas). O monitor circula.
- Demo do Assistant (slide 12): consulta 3 com `COUNT(*)` e pedir para ele explicar por que o número está alto.
- Se a turma estiver lenta: resolver a 5 junto, projetada.

### Lab 2 · AI Functions (1:10–1:45) · slides 13–15
- Explicar quando faz sentido (dado em texto) e o custo (uma chamada por linha). **Sempre LIMIT.**
- Exercício 3 usa a tabela já classificada (não rodar IA nas 400 linhas com a turma inteira).
- Discussão: os "Outros" do atendente viram categorias; em alguns casos a IA erra. **Resultado de IA também se confere.**

### Intervalo (1:45–1:55) · slide 16

### Lab 3 · Metric Views e dashboards (1:55–2:40) · slides 17–20
- **Parte A (20 min):** refazer consultas do Lab 1 nas Metric Views. As três discussões do slide 19 (notas) são o ponto alto:
  1. a definição de denominador (tomadores × ativos);
  2. foto atual × série histórica;
  3. saldo semiaditivo (R$ 437 mi × R$ 44,7 mi).
- **Parte B (25 min):** visualizações no SQL Editor (10 min), exploração do dashboard (7 min), demo de construção (8 min, [roteiro](../ambiente/dashboard-construcao.md#5-versão-curta-para-a-demo-ao-vivo-8-min)).
- **Opção B/C:** em vez da demo, os participantes criam um dashboard simples na pasta do sandbox.

### Lab 4 · Do Genie One ao SQL (2:40–3:10) · slides 21–25
- Passos 1–3 (15 min): cada um pergunta no agent **sem curadoria**, abre o SQL gerado, preenche a tabela do roteiro e compara com a `mv_credito`.
- Passo 4 (5 min): divergência. Deixe a turma achar antes de mostrar o slide 24.
- Passo 5 (10 min): demo **por dentro do Genie Agent Cooperados (Treinamento)**: instruções, definições, exemplos de SQL, benchmarks. Refazer a pergunta nele e comparar.
- **Opção B/C:** os participantes criam um Genie Agent simples no sandbox com uma instrução ("atual = último fechamento") e veem a resposta mudar.

### Fechamento (3:10–3:15) · slides 26–27
- Recapitular o fluxo e o checklist do analista.
- Canal de suporte e pesquisa de satisfação.

## Plano B

| Problema | O que fazer |
|---|---|
| Participante sem SQL access / sem warehouse | Monitor aciona a plataforma; enquanto isso, em dupla |
| `map('version','2.0')` não aceito nas AI Functions | Usar a assinatura clássica (fim do Lab 2 no `gabarito.sql`) |
| AI Functions lentas ou indisponíveis | Fazer o Lab 2 só sobre `atendimentos_classificados` |
| Metric View com erro de runtime | Usar o warehouse Serverless; em último caso, mostrar o YAML e fazer o lab com as consultas do Lab 1 |
| Agent sem curadoria "acerta" a pergunta | Usar D1–D3 do `gabarito.sql` como SQL gerado de exemplo |
| Turma não terminou o Lab 1 | Distribuir as consultas prontas do gabarito para o Lab 3 |

## Perguntas frequentes

- **"Se o Databricks SQL access permite criar, por que não posso?"** Política da Ailos: em produção, a criação fica com o time de dados. O treinamento mostra como os objetos funcionam para vocês validarem e pedirem melhorias com precisão.
- **"Quando uso a Metric View e quando escrevo a consulta?"** Métrica de negócio que já existe na Metric View: use a Metric View. Investigação nova ou validação: consulta própria, comparada com a Metric View.
- **"Posso gravar o resultado das AI Functions numa tabela?"** No dia a dia, quem materializa é o time de dados (custo e governança). Na turma, só consulta com LIMIT.
