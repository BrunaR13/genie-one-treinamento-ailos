# Guia do instrutor: Genie One para usuários de negócio (versão dados reais)

**Treinamento 1** · público consumidor, sem SQL · 2h15 · perfil Consumer
**Equipe por turma:** 1 instrutor(a) + 1 monitor(a) · até 25–30 participantes

Esta versão usa os **Genie Agents já disponíveis no ambiente da Ailos**, sem dados fictícios. Ela acompanha o [deck da versão dados reais](../deck/index.html) slide a slide. No deck, aperte **N** para ver as notas do apresentador, **F** para tela cheia e **P** para imprimir/gerar PDF.

---

## Antes do dia

- [ ] Todos os itens do [checklist de preparação](checklist-preparacao.md) com status ✅
- [ ] Preencher o [gabarito da turma](gabarito-modelo.md) **na véspera**, com um usuário **Consumer** de teste com as mesmas permissões da turma (não com o seu usuário de admin)
- [ ] Escolher uma `[Cooperativa X]` que **todos da turma enxerguem**. Em turma mista, combinar que cada um usa a própria cooperativa
- [ ] Testar a pergunta de mascaramento (CPF) com o usuário Consumer. Se o dado aparecer aberto, **não** fazer a demo e avisar a governança
- [ ] Imprimir o [guia de bolso](../guia-de-bolso/index.html) (1 por participante) e o [roteiro do hands-on](../hands-on/roteiro.md) (opcional)
- [ ] Substituir os campos destacados em amarelo no deck e no guia de bolso (nomes dos agents, cooperativa, endereço do Genie One, canal oficial, links), **numa cópia interna**
- [ ] Conferir que a skill `/explorar-cooperados` está publicada, aponta para os agents reais e foi compartilhada com o grupo da turma
- [ ] Preparar uma conversa "de backup" já respondida para cada missão (plano B se o Genie One estiver lento)

## No dia, 15 min antes

- [ ] Projetor/compartilhamento de tela com zoom do navegador em 125–150%
- [ ] Genie One aberto com o usuário de demonstração, em uma conversa nova
- [ ] Notificações e outras abas fechadas: a tela projetada vai mostrar dados reais
- [ ] Monitor com a lista de participantes e o contato do time de plataforma para problemas de acesso

---

## Roteiro por bloco

### Bloco 1 · Abertura (0:00–0:10) · slides 1–5
- Apresentação rápida; pedir que todos abram o Genie One **agora** e testem o login. Quem não conseguir avisa o monitor já.
- Avisar a mudança de nomes: Databricks One → **Genie One**; Genie Spaces → **Genie Agents**.
- **Ler a regra de ouro em voz alta** (slide 2). Ela volta no final.

### Bloco 2 · O que é o Genie One e onde perguntar (0:10–0:25) · slides 6–9
- Demo ao vivo com a turma acompanhando.
- Mostrar a mesma pergunta no **chat geral** e **dentro do Genie Agent**. No agent, a resposta segue as definições cadastradas.
- Pergunta da demo: *"Quantos cooperados ativos existem por cooperativa?"* → conferir com o gabarito da turma.
- **Slide 9 (novo): cuidados com dados reais.** Perguntas agregadas, nada de copiar/fotografar resultados, números diferentes por permissão, dados que se atualizam. Citar a política de uso de dados da Ailos.
- Na demo projetada, faça **só perguntas agregadas**.
- **Mensagem-chave:** comece pelo Genie Agent do seu assunto.

### Bloco 3 · Como responde e por que é exploratório (0:25–0:40) · slides 10–13
- Na resposta da demo, apontar as três partes: resultado, fontes citadas e premissas.
- Exemplo do slide 12 (inadimplência sobre ativos × sobre tomadores): se já tiver os números do gabarito, use-os. Mostra que a pergunta incompleta gera números diferentes, ambos "certos".
- Pergunta à turma: *"Alguém já viu um número errado parar numa apresentação?"*

### Bloco 4 · Anatomia de uma boa pergunta (0:40–1:00) · slides 14–18
- Apresentar a fórmula (5 min) e as boas práticas (3 min).
- **Exercício em duplas (10 min):** reescrever as 6 perguntas vagas e testar 1 ou 2 no Genie Agent.
- Fechamento (2 min): 2 ou 3 duplas leem a sua versão; mostrar o slide 18 como sugestão.

### Intervalo (1:00–1:10) · slide 19

### Bloco 5 · Hands-on guiado (1:10–1:35) · slides 20–24
- Cada participante faz as missões sozinho. O monitor circula.
- Projetar a missão da vez e marcar o tempo (6/6/6/7 min).
- Ao final de cada missão, perguntar: *"Quem chegou num número diferente? Por quê?"* Com dados reais há **três causas possíveis**: premissa (período, definição), **permissão** (cada um vê sua cooperativa) e **atualização** dos dados. Usar o [gabarito da turma](gabarito-modelo.md).
- **Missão 3** cruza cadastro e cartões. Se nenhum agent tiver as duas coisas, ela é feita no chat geral: aproveite para mostrar as fontes citadas.
- **Missão 2** é a mais importante para a mensagem exploratória. Se o tempo apertar, encurte a Missão 3.

### Bloco 5b · Skills e agendamentos (1:35–1:45) · slides 25–27
- Demo: instalar a skill compartilhada `/explorar-cooperados` e rodar a pergunta da Missão 1 com ela.
- Demo: criar o agendamento de exemplo e clicar em **rodar agora**.
- Mini prática **somente se** o perfil Consumer permitir (ver checklist). Caso contrário, só demonstração.
- Reforçar o cuidado: e-mail com PDF **parece oficial, mas não é**.

### Bloco 6 · Exploração livre (1:45–2:00) · slide 28
- Cada um faz 2 ou 3 perguntas do dia a dia, no agent do seu assunto. Como o hands-on já foi com dados reais, aqui o foco é a **pergunta própria**, não o dado novo.
- Instrutor e monitor circulam e **anotam perguntas que o Genie One não respondeu bem** (vão para o time que mantém os Genie Agents).
- Nos últimos 3 minutos, 2 ou 3 voluntários compartilham uma pergunta e o que aprenderam ao refiná-la.

### Bloco 7 · Da hipótese à validação e encerramento (2:00–2:15) · slides 29–31
- Mostrar o fluxo: explore → registre → encaminhe → use o oficial.
- Preencher ao vivo o [registro de hipótese](../templates/registro-de-hipotese.md) com a hipótese da Missão 4.
- Retomar a **regra de ouro** (slide 30). Com dados reais ela pesa mais: o número "parece verdadeiro" porque é da Ailos, mas continua exploratório.
- Distribuir o guia de bolso e pedir a [pesquisa de satisfação](../../templates/pesquisa-satisfacao.md).

---

## Plano B

| Problema | O que fazer |
|---|---|
| Participante sem acesso ao Genie One | Monitor registra e aciona a plataforma; o participante faz em dupla com o colega |
| Genie Agent não aparece para o participante | Conferir o compartilhamento com o grupo; enquanto isso, fazer em dupla |
| Participante não enxerga a `[Cooperativa X]` | Usar a própria cooperativa; é um bom exemplo de permissão |
| Resposta mostra dado pessoal sem máscara | Parar a demo, não projetar, registrar e avisar a governança após a turma |
| Dados atualizados desde a conferência do gabarito | Explicar a diferença pela data de referência; é um bom exemplo de conferência |
| Genie One lento ou indisponível | Usar as conversas de backup já respondidas e conduzir a conferência em cima delas |
| Resposta muito diferente do gabarito | Abrir as premissas e a fonte com a turma. Se for erro do agent, anotar para o time de dados ajustar as instruções |
| Skills/agendamentos não permitidos no perfil | Bloco 5b vira só demonstração com o usuário do instrutor |
| Sobrou tempo | Desafios extras do roteiro e o [banco de perguntas](../hands-on/banco-de-perguntas.md) |

## Perguntas frequentes da turma

- **"Por que meu número é diferente do colega?"** Permissões diferentes, ou premissas diferentes. Abra as premissas e a fonte das duas respostas.
- **"Posso usar esse número na reunião de amanhã?"** Para conversa exploratória, sim. Para relatório, apresentação executiva ou decisão, valide com o time de dados, mesmo sendo dado real da Ailos.
- **"O Genie One aprende com o que eu pergunto?"** Ele pode lembrar das suas preferências (memória), mas as definições de negócio vêm do Genie Agent, mantido pelo time de dados.
- **"Ele vê dados que eu não posso ver?"** Não. As consultas rodam com as suas permissões.
