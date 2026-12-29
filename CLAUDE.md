# CLAUDE.md: contexto e histórico do projeto

Este repositório guarda o material de apoio dos treinamentos Genie One da Ailos:

- **Treinamento 1**: usuários de negócio, perfil Consumer, sem SQL, 2h15. Fica na raiz, com a v2 em `versao-dados-reais/`.
- **Treinamento 2**: analistas, Genie One + SQL, Consumer + Databricks SQL access, 3h15. Fica em `treinamento-2-sql/`.
- **Treinamento 3**: avançado, para quem constrói no workspace (não admins), Workspace access, 4h + 3h opcionais de hackathon. Fica em `treinamento-3-avancado/`. A sequência recomendada é T3 → T2 → T1. Use este arquivo para retomar o trabalho e ajustar os materiais quando chegarem as informações do cliente.

> ⚠️ **O repositório é PÚBLICO.** Nunca suba nomes reais de tabelas ou Genie Agents internos, números da Ailos, o gabarito preenchido da v2, nomes de pessoas do cliente ou qualquer dado de cooperado. Informação real vai numa **cópia interna** (Drive/SharePoint) ou em notas locais fora do repositório.

---

## Origem

- **T3:** a base é o PDF **"Plano de Treinamento — Avancado"**, em `Treinamentos/`: regras de uso seguro, 5 labs, governança de IA, hackathon, controles e pontos a confirmar.
- **T2:** a base é o PDF **"Plano de Treinamento — GenieSQL"** (Genie One + SQL para usuários intermediários), também em `Treinamentos/`. Ele tem a agenda, os labs, o checklist do analista, os acessos, as opções A/B/C de criação e os pontos a confirmar.
- **T1:** a base é o PDF **"Plano de Treinamento — Genie One para Usuários de Negócio (Ailos)"**, que fica fora do repositório, na pasta local `Treinamentos/`. Ele define a agenda, os blocos, as 4 missões, a regra de ouro, a preparação e os pontos a confirmar.
- A seção "Materiais de apoio" do PDF pedia: deck, guia de bolso, roteiro do hands-on e banco de perguntas. Também foi criado o que a seção "Preparação" do PDF implicava: ambiente fictício, configuração do Genie Agent, skill, gabarito, checklist e templates.
- Contexto: encerramento do projeto de anonimização e da migração do Denodo para o Databricks. Nomes novos: Databricks One virou **Genie One**; Genie Spaces viraram **Genie Agents**.

## Histórico

| Data | O que foi feito |
|---|---|
| 2026-12-29 | **v1 (dados fictícios)** criada na raiz: deck (30 slides), guia de bolso, roteiro, banco de perguntas, guia do instrutor, gabarito, checklist, templates e ambiente (gerador de dados, SQL, Genie Agent, skill). Repositório criado privado. |
| 2026-12-29 | Repositório tornado **público** a pedido da autora. GitHub Pages ainda **não** foi ativado. |
| 2026-12-29 | **v2 (dados reais, rascunho)** criada em `versao-dados-reais/`, para o caso de o hands-on usar os Genie Agents já existentes no ambiente da Ailos. Contém só os materiais que mudam. |
| 2026-12-29 | Este `CLAUDE.md` e a pasta `ferramentas/` criados para guardar o histórico e os scripts. |
| 2026-12-29 | **Treinamento 2** criado em `treinamento-2-sql/`: deck (27 slides), roteiro dos 4 labs, cola do analista, guia do instrutor, gabarito (md + sql), checklist, proposta A/B/C, pesquisa e ambiente (atendimentos fictícios, 2 Metric Views, dashboard, acessos/sandbox). |
| 2026-12-29 | **Treinamento 3** criado em `treinamento-3-avancado/`: deck (26 slides), roteiro dos 5 labs, cola do construtor, notebooks (Lab 2 com erros, Lab 4), exemplos de Genie Code, curadoria + benchmarks, roteiro do Designer, demo de governança, kit do hackathon, guia, gabarito, checklist, pesquisa e ambiente (base consolidada, Metric View de referência, sandbox). `gerar_atendimentos.py` do T2 passou a gerar também `atendimentos_rotulados.csv`, sem alterar o `atendimentos.csv`. |

## Decisões tomadas (e por quê)

- **Duas versões em paralelo**: ainda não se sabe se a Ailos vai usar dados fictícios ou os agents reais. A v2 tem só os arquivos que mudam; o que é igual (pesquisa de satisfação, por exemplo) aponta para a v1.
- **Cooperativa fictícia "Cooperativa Vale Verde"** como "cooperativa X" da v1. As outras são Serra Azul, Rio Claro, Litoral Sul e Campos Gerais. Nenhuma existe.
- **Definições propostas** (até a Ailos confirmar):
  - cooperado ativo: admitido até D e não desligado até D;
  - inadimplente: algum contrato com atraso > 90 dias no último fechamento; % padrão sobre tomadores de crédito;
  - cartão ativo: situação = "Ativo".
- **Dados fictícios com "histórias" de propósito**: leve piora da inadimplência no 2º semestre de 2026 e desaceleração das admissões em nov/dez. Servem ao exercício de hipótese (Missão 4 e Bloco 7).
- **Datas dos dados fictícios**: cadastro e cartões até 28/12/2026; fechamentos de crédito de 31/12/2025 a 30/11/2026. Ensina que "atualmente" é o último fechamento, não hoje.
- **Na v2 o gabarito vira modelo a preencher na véspera**, com um usuário Consumer de teste. Números reais mudam com a atualização dos dados e com a permissão de cada um.
- **A v2 ganhou um slide novo (9) de cuidados com dados reais**: só perguntas agregadas, não copiar/fotografar, diferenças por permissão, dados que se atualizam. Por isso o deck v2 tem 31 slides e a numeração do guia do instrutor v2 é deslocada em +1 a partir do slide 9.
- **Campos a preencher** ficam entre colchetes (`[Cooperativa X]`), destacados em amarelo no HTML (classe CSS `.pendente`).

## Estrutura

```
/                          v1 · dados fictícios
├── index.html             página inicial (GitHub Pages) com links para v1 e v2
├── deck/index.html        deck HTML autocontido (← → navega, N notas, F tela cheia, P PDF)
├── guia-de-bolso/         1 página A4 (HTML imprimível)
├── hands-on/              roteiro.md (4 missões) e banco-de-perguntas.md
├── instrutor/             guia-do-instrutor.md, gabarito.md, checklist-preparacao.md
├── templates/             registro-de-hipotese.md, pesquisa-satisfacao.md
├── ambiente/              gerar_dados.py, dados/*.csv (seed 42), 01_criar_tabelas.sql,
│                          02_consultas_gabarito.sql, genie-agent-configuracao.md,
│                          skill-explorar-cooperados/SKILL.md
├── versao-dados-reais/    v2 · Genie Agents reais (mesma estrutura, só o que muda)
│   ├── instrutor/gabarito-modelo.md        (substitui o gabarito.md)
│   └── ambiente/preparacao-genie-agents.md (substitui o ambiente fictício)
├── treinamento-2-sql/     T2 · Genie One + SQL (analistas)
│   ├── deck/, guia-de-bolso/ (cola do analista), labs/roteiro.md
│   ├── instrutor/          guia, gabarito.md + gabarito.sql, checklist, proposta-criacao-controlada.md
│   ├── ambiente/           gerar_atendimentos.py, dados/ (atendimentos + rotulados),
│   │                       01_atendimentos_e_metric_views.sql, 02_acessos_e_sandbox.sql, dashboard-construcao.md
│   └── templates/          pesquisa-satisfacao.md
├── treinamento-3-avancado/ T3 · Avançado (quem constrói)
│   ├── deck/, guia-de-bolso/ (cola do construtor), labs/roteiro.md
│   ├── notebooks/          lab2 com erros + gabarito, lab4 AI Functions (formato .py Databricks)
│   ├── genie-code/         instruções, skill analise-carteira, agendamentos
│   ├── genie-agent/        curadoria.md (instruções, SQL de exemplo, benchmarks)
│   ├── designer/           roteiro-lab5.md · governanca/ demo-governanca.md · hackathon/ kit-hackathon.md
│   ├── instrutor/          guia, gabarito, checklist
│   ├── ambiente/           01_base_consolidada_e_metric_view.sql, 02_acessos_e_sandbox.sql
│   └── templates/          pesquisa-satisfacao.md
└── ferramentas/           scripts de apoio (ver abaixo)
```

## Pendências com o cliente

Vêm dos "Pontos a confirmar" do PDF e da v2:

1. **v1 ou v2?** Dados fictícios ou Genie Agents reais.
2. **Quais Genie Agents** serão usados (v2), e se algum cruza cadastro + cartões (Missão 3). Se nenhum cruzar, a Missão 3 vai pelo chat geral.
3. **Cooperativa dos exemplos**: na v2, precisa ser uma que todos da turma enxerguem.
4. **Definições oficiais** de inadimplente, cooperado ativo e cartão ativo.
5. **Canal oficial** para levar hipóteses ao time de dados.
6. **Endereço oficial** do Genie One.
7. **Formato das turmas** (presencial/online), número de participantes, datas; turmas mistas ou por cooperativa.
8. **Dados reais** que cada turma explora no Bloco 6.
9. Se o perfil **Consumer pode criar skills e agendamentos**. Se não puder, o Bloco 5b vira só demonstração.
10. **Política de uso de dados** (LGPD/classificação) para citar no slide 9 da v2, e política de agendamentos.
11. Nome do instrutor, link da pesquisa de satisfação, link do material.
12. Ativar ou não o **GitHub Pages**.
13. **Decisão da autora (em aberto):** tirar ou não do repositório público o `treinamento-2-sql/instrutor/proposta-criacao-controlada.md`. Ele traz a posição da Ailos ("não quer usuários criando objetos") e o texto de negociação das opções A/B/C. A alternativa é manter só uma cópia local.

## Como ajustar quando chegar informação do cliente

### Onde está cada campo a preencher

| Campo | Onde aparece |
|---|---|
| `[Cooperativa X]` / `[sua cooperativa]` | v2: deck, guia de bolso, roteiro, banco de perguntas, guia do instrutor, gabarito-modelo, registro de hipótese |
| `[Genie Agent de Cooperados]`, `[...de Crédito]`, `[...de Cartões]`, `[Genie Agent que tenha cadastro + cartões]` | v2: deck (slides 8, 9, 19, notas das missões), roteiro, banco de perguntas, preparacao-genie-agents, skill, guia de bolso (`[Cooperados]`, `[Crédito]`) |
| `[endereço oficial ...]` | deck slide 8 e guia de bolso (v1 e v2) |
| `[canal oficial]` / `[canal definido pela Ailos]` | deck slide de "Da hipótese à validação", guia de bolso, registro de hipótese (v1 e v2) |
| `[nome]`, `[link]`, `[link do repositório / site]` | deck slides 1 e final (v1 e v2) |
| `[confirmar com a governança]` / `[lista de agents]` | deck slide "Agora é com os seus dados" (v1 / v2) |
| `[política da Ailos]` | deck v2 slide 9 (notas) |
| `[definição oficial Ailos, ...]` | v2: preparacao-genie-agents.md e skill |
| Definições propostas (texto corrido) | v1: genie-agent-configuracao.md, skill, gabarito.md, notas do deck |

Para listar todos de novo: `grep -rnoE '\[[^]]*(Genie Agent|Cooperativa X|oficial|canal|link|nome|política|lista de agents)[^]]*\]' --include=*.md --include=*.html .`

### Regras para os ajustes

- **Informação pública, ou que pode ser pública** (formato da turma, se o Consumer pode criar skills, estrutura da agenda): pode ser ajustada direto aqui.
- **Informação interna do cliente** (nomes de agents, tabelas, números, definições internas, canal com e-mail/nomes): preencha numa **cópia interna** dos materiais. Aqui, no máximo, troque o texto do placeholder por algo genérico.
- Se a decisão for **só v1** ou **só v2**, não apague a outra sem confirmar com a autora.
- Ao mudar a **numeração de slides**, atualize o guia do instrutor da mesma versão (ele cita números de slide) e a tabela acima.
- Ao mudar uma **definição de negócio na v1**, mantenha alinhados: `ambiente/genie-agent-configuracao.md`, `ambiente/skill-explorar-cooperados/SKILL.md`, `instrutor/gabarito.md`, `02_consultas_gabarito.sql` e as notas do deck. Depois recalcule o gabarito.
- **Deck v2**: foi gerado a partir do deck v1 por `ferramentas/gerar_deck_v2.py`. Se mudar algo **comum** às duas versões no v1 e o v2 ainda não tiver sido editado à mão, dá para regenerar. Se o v2 já foi editado, edite os dois à mão.
- O tom dos textos segue o PDF: português do Brasil, frases curtas, sem jargão técnico para o participante.

### Validações depois de editar

- **Deck**: abra no navegador e rode `ferramentas/verificar_layout.js` no console. Nenhum slide deve passar de ~690 px.
- **Guia de bolso**: precisa caber em **1 página A4**. Altura ≤ 297 mm (snippet no fim do `verificar_layout.js`). Hoje: v1 ≈ 277 mm, v2 ≈ 291 mm, ou seja, a v2 tem pouca folga.
- **Dados fictícios / gabarito (v1)**: se regenerar os dados com outra semente, rode `python3 -I ferramentas/calcular_gabarito.py ambiente/dados` (e `..._extras.py`) e atualize `instrutor/gabarito.md`, as notas das missões no deck e os slides 11/17.
- **SQL**: `01_criar_tabelas.sql` e `02_consultas_gabarito.sql` **ainda não foram executados num workspace**. Os números do gabarito vêm do cálculo em Python sobre os CSVs. Rode e compare antes da primeira turma.

---

## Treinamento 2 · Genie One + SQL (`treinamento-2-sql/`)

### Decisões
- **Mesmo repositório e mesmos dados fictícios do T1**: o PDF reaproveita as 4 perguntas do T1 em SQL. O T2 só acrescenta objetos ao schema `treinamento.genie_one_ficticio`.
- **Dado novo**: `atendimentos`, com 400 textos fictícios (jul a dez/2026) para o Lab 2. A coluna `motivo_registrado` tem ~15% de ruído de propósito ("Outros" ou errado), para comparar com a `ai_classify`. A tabela `atendimentos_classificados` é gerada **uma vez pelo instrutor**, para a turma não rodar IA nas 400 linhas.
- **Metric Views**:
  - `mv_cooperados` é a **foto atual**: não calcula ativos no fim de meses passados. Isso é proposital, para a discussão do Lab 3.
  - `mv_credito` é a **foto mensal**. O saldo é semiaditivo: sem filtrar `data_referencia` dá R$ 437,75 mi em vez de R$ 44,75 mi. Também proposital.
  - Os nomes das medidas e dimensões estão em snake_case (sem acento nem espaço), para facilitar o SQL.
- **Divergências do Lab 4**:
  - D1, sem data de referência: 12,01%;
  - D2, contando contratos: 3,40%;
  - D3, JOIN com cartões: 6.279 em vez de 5.489;
  - o correto é 4,04%.
  - Para provocar ao vivo, usa-se um Genie Agent **"Cooperados (sem curadoria)"**. Como a resposta não é determinística, o plano B é mostrar as consultas fixas do `gabarito.sql`.
- **AI Functions** na sintaxe com `map('version','2.0')`, com a assinatura clássica documentada como plano B.
- **Dashboard**: há um roteiro de construção (`ambiente/dashboard-construcao.md`), mas **não** um `.lvdash.json`, porque ainda não houve um workspace para testar.
- **Alerta**: a consulta usa as tabelas base, não a Metric View, porque não está confirmado que uma Metric View aceita subconsulta no `WHERE`.
- **Opção A (só demonstração)** é o padrão nos materiais. B e C aparecem nas notas e no guia do instrutor como variação; a agenda não muda.

### Pendências com o cliente (T2)
1. Como garantir a restrição de criação para quem receber Databricks SQL access (o entitlement permite criar).
2. Opção A, B ou C para a parte de criação.
3. Schema de treinamento com dados fictícios e grupo temporário `treinamento-ws2`.
4. Se as AI Functions podem ser usadas no warehouse do treinamento.
5. Quais Metric Views e dashboards oficiais já existem para usar como exemplo.
6. Canal de suporte; formato, participantes e datas das turmas.

### Campos a preencher (T2)
`[nome]` (deck slide 1) · `[warehouse do treinamento]` (roteiro) · `[opção A: só demo · opção B/C: sandbox]` (deck slide 20) · `[canal de suporte]` e `[link]` (deck slide 26, cola do analista).

### Validações (T2)
- `01_atendimentos_e_metric_views.sql`, `02_acessos_e_sandbox.sql` e `instrutor/gabarito.sql` **ainda não foram executados**. Os números vêm de `ferramentas/calcular_gabarito_t2.py`.
- Cola do analista: ≈ 291 mm, ou seja, pouca folga no A4. Os blocos `<pre>` não podem estourar a largura; confira com `scrollWidth > clientWidth`.
- Se mudar uma definição (inadimplente, ativo), alinhe: YAML das Metric Views, `gabarito.sql`, `gabarito.md`, notas do deck, roteiro e as instruções do Genie Agent do T1.

## Treinamento 3 · Avançado (`treinamento-3-avancado/`)

### Decisões
- **Regras de uso seguro** em destaque: slide 2, um lembrete na abertura de cada lab, slide 25, roteiro e cola. A redação ainda depende de validação da governança da Ailos.
- **`base_cooperados_ref`** (1 linha por cooperado: cadastro e cartões hoje, crédito no último fechamento) faz duas coisas: é a fonte da Metric View do Lab 3, seguindo a regra de uma fonte de fatos para Genie, e é o resultado esperado do Lab 5 no Designer. O Lab 3 vem antes do Lab 5, por isso o instrutor cria a versão de referência e o participante troca a `source` no fim do Lab 5, fechando o ciclo.
- **`mv_indicadores_ref`**: o `pct_cartao_ativo` conta só cooperados ativos (5.489 / 10.424 = 52,66%). A medida de saldo chama `saldo_devedor_total`, para não coincidir com o nome da coluna.
- **Lab 2**: notebook com 3 erros propositais.
  - Um quebra a execução: `data_admisao`.
  - Dois são silenciosos: `isNotNull` no filtro de ativos dá 1.576, e `F.month` mistura os anos.
- **Lab 4**: amostra rotulada de 60 atendimentos; o atendente acerta 53/60 (88,3%). O passo de "processar só o necessário" reclassifica só os 42 "Outros".
- **Projeção do Lab 1C**: varia com o método. A tendência de 2026 dá ≈10.803 em mar/27; os últimos 3 meses dão ≈10.577.
- **Criação** só em `treinamento.ws3_sandbox`, com sufixo das iniciais do participante.
- **Hackathon**: 6 missões somando 100 pontos, mais bônus; uso inseguro é eliminatório.
- **Tempo de governança**: o PDF diz 15 min na agenda e 20 min no detalhamento. Ficou registrado como ponto a confirmar.

### Pendências com o cliente (T3)
1. Redação oficial das regras de uso seguro.
2. Se o upload de dados pela interface será desabilitado no workspace do treinamento (e se isso cobre a importação de arquivos no Designer, ponto a confirmar pela Databricks).
3. Política de conectores externos no Genie One e no Genie Code.
4. Demonstração opcional de IA em documentos (sim/não).
5. Formato do hackathon: cenário fictício ou caso real anonimizado; data e prêmios.
6. Se os participantes poderão criar Metric Views e Genie Agents no schema de treinamento.
7. Tempo do bloco de governança (15 × 20 min).

### Campos a preencher (T3)
`[nome]`, `[redação oficial]` (deck slides 1–2) · `[data e formato]`, `[link]` (slides 24 e 26) · `[repo Git do treinamento]` (roteiro-lab5) · `[endpoint disponível no workspace]` (notebook do Lab 4) · `[habilitado / desabilitado]` (demo-governanca).

### Validações (T3)
- SQL, notebooks e Metric View **ainda não foram executados**. Os números vêm de `ferramentas/calcular_gabarito_t3.py`.
- A acurácia da IA no Lab 4 só existe depois de rodar; há um campo para anotar no gabarito.
- A cola do construtor mede ≈ 282 mm (cabe em A4).

## Ferramentas

| Script | Para quê |
|---|---|
| `ambiente/gerar_dados.py` | Gera os CSVs fictícios (`--seed 42` é o padrão e bate com o gabarito) |
| `ferramentas/calcular_gabarito.py` | Missões 1–4 a partir dos CSVs |
| `ferramentas/calcular_gabarito_extras.py` | Demo, desafios extras e números auxiliares |
| `ferramentas/gerar_deck_v2.py` | Deck v2 a partir do v1 (substituições exatas; sobrescreve o v2) |
| `ferramentas/calcular_gabarito_t2.py` | Números do gabarito do Treinamento 2 (Lab 1, Lab 3, divergências do Lab 4) |
| `treinamento-2-sql/ambiente/gerar_atendimentos.py` | Textos fictícios de atendimento (T2, Lab 2) |
| `ferramentas/calcular_gabarito_t3.py` | Números do gabarito do Treinamento 3 (base consolidada, Metric View, projeção) |
| `ferramentas/verificar_layout.js` | Checagem de layout do deck e do guia de bolso no navegador |

## Git / GitHub

- Conta: **BrunaR13** (GitHub pessoal), repositório `BrunaR13/genie-one-treinamento-ailos`, branch `main`.
- Mensagens de commit em português, terminando com `Co-authored-by: Isaac <no-reply@databricks.com>`.
- Os hooks de pre-commit da Databricks fazem varredura de segredos. Mesmo assim, confira se não há dado do cliente antes de cada push, porque o repositório é público.
