# Versão 2: com os Genie Agents reais da Ailos

Use esta versão se o treinamento for feito nos **Genie Agents já disponíveis no ambiente da Ailos**, sem o ambiente de dados fictícios.

> 🟨 **Status: rascunho.** Ainda falta confirmar com a Ailos quais Genie Agents serão usados, a cooperativa dos exemplos e as definições oficiais. Tudo que depende disso está marcado como `[campo a preencher]` (em amarelo no deck e no guia de bolso). Ver o [checklist](instrutor/checklist-preparacao.md#pontos-a-confirmar-com-a-ailos).

> ⚠️ **Repositório público.** Não coloque aqui nomes reais de tabelas, números da Ailos ou o gabarito preenchido. Preencha os campos numa **cópia interna** dos materiais.

## O que muda em relação à versão com dados fictícios

| Material | O que muda | Arquivo |
|---|---|---|
| Deck | Novo slide 9 "Hoje vamos usar dados reais" (cuidados de uso); agents e cooperativa viram campos; notas sem números fixos; 31 slides | [`deck/index.html`](deck/index.html) |
| Guia de bolso | Agents do seu assunto, cooperativa genérica e lembrete de perguntas agregadas | [`guia-de-bolso/index.html`](guia-de-bolso/index.html) |
| Roteiro do hands-on | Indica o agent de cada missão; cuidados com dados reais; o que fazer se não enxergar a cooperativa | [`hands-on/roteiro.md`](hands-on/roteiro.md) |
| Banco de perguntas | Perguntas genéricas, só agregadas; aviso para remover as que os dados não suportam | [`hands-on/banco-de-perguntas.md`](hands-on/banco-de-perguntas.md) |
| Gabarito | Vira **modelo a preencher na véspera** com usuário Consumer (números reais mudam) | [`instrutor/gabarito-modelo.md`](instrutor/gabarito-modelo.md) |
| Guia do instrutor | Numeração de slides, cuidados na demo projetada, 3 causas de diferença (premissa, permissão, atualização), plano B ampliado | [`instrutor/guia-do-instrutor.md`](instrutor/guia-do-instrutor.md) |
| Checklist de preparação | Sai o ambiente fictício; entram levantamento dos agents, permissões/mascaramento, gabarito da véspera, carga no warehouse | [`instrutor/checklist-preparacao.md`](instrutor/checklist-preparacao.md) |
| Ambiente | Em vez de criar dados: levantar, testar e ajustar os agents existentes | [`ambiente/preparacao-genie-agents.md`](ambiente/preparacao-genie-agents.md) |
| Skill `/explorar-cooperados` | Aponta para os agents reais e recusa listar cooperados | [`ambiente/skill-explorar-cooperados/SKILL.md`](ambiente/skill-explorar-cooperados/SKILL.md) |
| Registro de hipótese | Exemplo ilustrativo, sem números do ambiente fictício | [`templates/registro-de-hipotese.md`](templates/registro-de-hipotese.md) |

## O que não muda

Use os da versão original:

- [Pesquisa de satisfação](../templates/pesquisa-satisfacao.md)
- Agenda, objetivos, regra de ouro, fórmula da boa pergunta e checklist de conferência (já estão dentro do deck e do guia de bolso)

## Agenda

Igual à original. Só muda o Bloco 5 (hands-on nos agents reais) e o Bloco 6, que deixa de ser "o primeiro contato com dados reais" e passa a focar nas **perguntas do dia a dia** de cada participante.
