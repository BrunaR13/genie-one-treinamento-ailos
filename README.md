# Genie One · Treinamentos Ailos

Material de apoio dos treinamentos Genie One da Ailos: **Treinamento 1** (usuários de negócio, sem SQL), **Treinamento 2** (analistas, Genie One + SQL) e **Treinamento 3** (avançado, quem constrói no workspace).

> **Regra de ouro:** o Genie One ajuda a explorar e levantar hipóteses. Número para relatório, apresentação executiva ou decisão de negócio precisa ser validado por um analista de dados.

> Histórico, decisões, pendências e como ajustar os materiais: ver [`CLAUDE.md`](CLAUDE.md).

## Treinamentos

| Treinamento | Público | Onde |
|---|---|---|
| **1 · Genie One** | Usuários de negócio, sem SQL · 2h15 · Consumer | raiz deste repositório (e [`versao-dados-reais/`](versao-dados-reais/README.md)) |
| **2 · Genie One + SQL** | Analistas e usuários com SQL · 3h15 · Consumer + Databricks SQL | [`treinamento-2-sql/`](treinamento-2-sql/README.md) |
| **3 · Avançado** | Analistas, engenheiros e cientistas que constroem · 4h (+3h hackathon) · Workspace access | [`treinamento-3-avancado/`](treinamento-3-avancado/README.md) |

**Sequência recomendada:** T3 → T2 → T1 (quem constrói vem primeiro).

## Treinamento 1 · duas versões

| Versão | Quando usar | Onde |
|---|---|---|
| **1 · Dados fictícios** | Hands-on num Genie Agent de treinamento, com dados gerados (gabarito pronto) | raiz deste repositório |
| **2 · Dados reais** *(rascunho)* | Hands-on nos Genie Agents já disponíveis no ambiente da Ailos | [`versao-dados-reais/`](versao-dados-reais/README.md) |

A versão 2 contém só os materiais que mudam. Ainda depende de confirmação com a Ailos (agents, cooperativa, definições).

## Conteúdo (versão 1 · dados fictícios)

| Público | Material | Arquivo |
|---|---|---|
| Participantes | Guia de bolso (1 página, imprimível) | [`guia-de-bolso/index.html`](guia-de-bolso/index.html) |
| Participantes | Roteiro do hands-on (4 missões) | [`hands-on/roteiro.md`](hands-on/roteiro.md) |
| Participantes | Banco de perguntas por tema | [`hands-on/banco-de-perguntas.md`](hands-on/banco-de-perguntas.md) |
| Participantes | Modelo de registro de hipótese | [`templates/registro-de-hipotese.md`](templates/registro-de-hipotese.md) |
| Instrutor | Deck (30 slides, com notas) | [`deck/index.html`](deck/index.html) |
| Instrutor | Guia do instrutor | [`instrutor/guia-do-instrutor.md`](instrutor/guia-do-instrutor.md) |
| Instrutor | Gabarito das missões | [`instrutor/gabarito.md`](instrutor/gabarito.md) |
| Instrutor | Checklist de preparação e pontos a confirmar | [`instrutor/checklist-preparacao.md`](instrutor/checklist-preparacao.md) |
| Instrutor | Pesquisa de satisfação | [`templates/pesquisa-satisfacao.md`](templates/pesquisa-satisfacao.md) |
| Time de dados | Dados fictícios, SQL, Genie Agent e skill | [`ambiente/`](ambiente/README.md) |

## Como usar o deck e o guia de bolso

São arquivos HTML autocontidos: abra no navegador (localmente ou pelo GitHub Pages).

- **Deck:** `←` `→` navegam · `N` mostra as notas do apresentador · `F` tela cheia · `P` imprime/gera PDF (use "Salvar como PDF", sem margens).
- **Guia de bolso:** botão "Imprimir / salvar PDF", formato A4.

Os campos em **amarelo** (endereço do Genie One, canal oficial, links) precisam ser preenchidos antes da turma. Ver o [checklist](instrutor/checklist-preparacao.md#campos-a-preencher-nos-materiais).

## Agenda

| Horário | Bloco | Formato |
|---|---|---|
| 0:00–0:10 | Abertura: objetivos e regras do jogo | Apresentação |
| 0:10–0:25 | O que é o Genie One e onde perguntar | Demo ao vivo |
| 0:25–0:40 | Como o Genie One responde e por que é exploratório | Apresentação + demo |
| 0:40–1:00 | Anatomia de uma boa pergunta | Exercício em duplas |
| 1:00–1:10 | Intervalo | |
| 1:10–1:35 | Hands-on guiado (dados fictícios) | Prática individual |
| 1:35–1:45 | Indo além: skills e agendamentos | Demo + mini prática |
| 1:45–2:00 | Exploração livre nos dados reais | Prática individual |
| 2:00–2:15 | Da hipótese à validação e encerramento | Discussão |

## Sobre os dados

Todos os dados do hands-on são **fictícios**, gerados por [`ambiente/gerar_dados.py`](ambiente/gerar_dados.py). As cooperativas (Vale Verde, Serra Azul, Rio Claro, Litoral Sul, Campos Gerais) não existem. Não há CPF, nome ou qualquer informação real de cooperado.
