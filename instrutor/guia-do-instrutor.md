# Guia do instrutor: Genie One para usuários de negócio

**Treinamento 1** · público consumidor, sem SQL · 2h15 · perfil Consumer
**Equipe por turma:** 1 instrutor(a) + 1 monitor(a) · até 25–30 participantes

Este guia acompanha o [deck](../deck/index.html) slide a slide. No deck, aperte **N** para ver as notas do apresentador, **F** para tela cheia e **P** para imprimir/gerar PDF.

---

## Antes do dia

- [ ] Todos os itens do [checklist de preparação](checklist-preparacao.md) com status ✅
- [ ] Rodar as 4 missões no Genie Agent do treinamento com um usuário **Consumer** de teste (não com o seu usuário de admin) e comparar com o [gabarito](gabarito.md)
- [ ] Imprimir o [guia de bolso](../guia-de-bolso/index.html) (1 por participante) e o [roteiro do hands-on](../hands-on/roteiro.md) (opcional)
- [ ] Substituir os campos destacados em amarelo no deck e no guia de bolso: endereço do Genie One, canal oficial, link da pesquisa, nome do instrutor
- [ ] Conferir que a skill `/explorar-cooperados` está publicada e compartilhada com o grupo da turma
- [ ] Preparar uma conversa "de backup" já respondida para cada missão (plano B se o Genie One estiver lento)

## No dia, 15 min antes

- [ ] Projetor/compartilhamento de tela com zoom do navegador em 125–150%
- [ ] Genie One aberto com o usuário de demonstração, em uma conversa nova
- [ ] Monitor com a lista de participantes e o contato do time de plataforma para problemas de acesso

---

## Roteiro por bloco

### Bloco 1 · Abertura (0:00–0:10) · slides 1–5
- Apresentação rápida; pedir que todos abram o Genie One **agora** e testem o login. Quem não conseguir avisa o monitor já.
- Avisar a mudança de nomes: Databricks One → **Genie One**; Genie Spaces → **Genie Agents**.
- **Ler a regra de ouro em voz alta** (slide 2). Ela volta no final.

### Bloco 2 · O que é o Genie One e onde perguntar (0:10–0:25) · slides 6–8
- Demo ao vivo com a turma acompanhando.
- Mostrar a mesma pergunta no **chat geral** e **dentro do Genie Agent**. No agent, a resposta segue as definições cadastradas.
- Pergunta da demo: *"Quantos cooperados ativos existem por cooperativa?"* → total 10.424.
- **Mensagem-chave:** comece pelo Genie Agent do seu assunto.

### Bloco 3 · Como responde e por que é exploratório (0:25–0:40) · slides 9–12
- Na resposta da demo, apontar as três partes: resultado, fontes citadas e premissas.
- Exemplo do slide 11 (1,4% × 4,0%): mostra que a pergunta incompleta gera números diferentes, ambos "certos".
- Pergunta à turma: *"Alguém já viu um número errado parar numa apresentação?"*

### Bloco 4 · Anatomia de uma boa pergunta (0:40–1:00) · slides 13–17
- Apresentar a fórmula (5 min) e as boas práticas (3 min).
- **Exercício em duplas (10 min):** reescrever as 6 perguntas vagas e testar 1 ou 2 no Genie Agent.
- Fechamento (2 min): 2 ou 3 duplas leem a sua versão; mostrar o slide 17 como sugestão.

### Intervalo (1:00–1:10) · slide 18

### Bloco 5 · Hands-on guiado (1:10–1:35) · slides 19–23
- Cada participante faz as missões sozinho. O monitor circula.
- Projetar a missão da vez e marcar o tempo (6/6/6/7 min).
- Ao final de cada missão, perguntar: *"Quem chegou num número diferente? Por quê?"* Usar o [gabarito](gabarito.md) para explicar as variações.
- **Missão 2** é a mais importante para a mensagem exploratória. Se o tempo apertar, encurte a Missão 3.

### Bloco 5b · Skills e agendamentos (1:35–1:45) · slides 24–26
- Demo: instalar a skill compartilhada `/explorar-cooperados` e rodar a pergunta da Missão 1 com ela.
- Demo: criar o agendamento de exemplo e clicar em **rodar agora**.
- Mini prática **somente se** o perfil Consumer permitir (ver checklist). Caso contrário, só demonstração.
- Reforçar o cuidado: e-mail com PDF **parece oficial, mas não é**.

### Bloco 6 · Exploração livre nos dados reais (1:45–2:00) · slide 27
- Cada um faz 2 ou 3 perguntas do dia a dia nos dados a que já tem acesso.
- Instrutor e monitor circulam e **anotam perguntas que o Genie One não respondeu bem** (vão para o time que mantém os Genie Agents).
- Nos últimos 3 minutos, 2 ou 3 voluntários compartilham uma pergunta e o que aprenderam ao refiná-la.

### Bloco 7 · Da hipótese à validação e encerramento (2:00–2:15) · slides 28–30
- Mostrar o fluxo: explore → registre → encaminhe → use o oficial.
- Preencher ao vivo o [registro de hipótese](../templates/registro-de-hipotese.md) com a hipótese da Missão 4.
- Retomar a **regra de ouro** (slide 29).
- Distribuir o guia de bolso e pedir a [pesquisa de satisfação](../templates/pesquisa-satisfacao.md).

---

## Plano B

| Problema | O que fazer |
|---|---|
| Participante sem acesso ao Genie One | Monitor registra e aciona a plataforma; o participante faz em dupla com o colega |
| Genie Agent do treinamento não aparece | Conferir o compartilhamento com o grupo; enquanto isso, fazer em dupla |
| Genie One lento ou indisponível | Usar as conversas de backup já respondidas e conduzir a conferência em cima delas |
| Resposta muito diferente do gabarito | Ótimo momento didático: abrir as premissas e a fonte com a turma |
| Skills/agendamentos não permitidos no perfil | Bloco 5b vira só demonstração com o usuário do instrutor |
| Sobrou tempo | Desafios extras do roteiro e o [banco de perguntas](../hands-on/banco-de-perguntas.md) |

## Perguntas frequentes da turma

- **"Por que meu número é diferente do colega?"** Permissões diferentes, ou premissas diferentes. Abra as premissas e a fonte das duas respostas.
- **"Posso usar esse número na reunião de amanhã?"** Para conversa exploratória, sim. Para relatório, apresentação executiva ou decisão, valide com o time de dados.
- **"O Genie One aprende com o que eu pergunto?"** Ele pode lembrar das suas preferências (memória), mas as definições de negócio vêm do Genie Agent, mantido pelo time de dados.
- **"Ele vê dados que eu não posso ver?"** Não. As consultas rodam com as suas permissões.
