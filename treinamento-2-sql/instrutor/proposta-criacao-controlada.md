# Proposta: criação em ambiente controlado

A Ailos não quer usuários criando objetos. Esta proposta trata essa preocupação e, ao mesmo tempo, garante que os analistas entendam como os objetos funcionam.

## Por que vale incluir

1. **Entender para validar.** No Treinamento 1, a Ailos definiu que hipóteses do Genie One devem ser validadas por um analista. Para validar bem, o analista precisa saber como o Genie Agent chega a uma resposta: instruções, definições e exemplos de SQL. Quem já montou um agent entende na prática por que a mesma pergunta pode ter respostas diferentes.
2. **Melhores pedidos ao time de dados.** Quem entende como um dashboard ou agent é construído sabe pedir melhorias e reportar problemas com precisão.
3. **O acesso já permite criar.** Com Databricks SQL access, a criação é tecnicamente possível. É melhor que o primeiro contato aconteça num ambiente controlado, com orientação, do que sozinho e com dados reais.
4. **Menos atalhos fora da plataforma.** Usuários que não entendem as ferramentas tendem a exportar dados para planilhas, fora da governança.

## Controles sugeridos

| Controle | Como implementar |
|---|---|
| **Ambiente isolado** | Schema `treinamento.ws2_sandbox`, só com dados fictícios; sem acesso a dados reais durante a criação |
| **Acesso temporário** | Grupo `treinamento-ws2` com permissão de criação só durante a sessão, removida depois |
| **Sem compartilhamento** | Objetos salvos em `/Workspace/Shared/Treinamento-WS2`, visíveis só para o participante e o instrutor |
| **Limpeza ao final** | Script de limpeza (parte C de [`02_acessos_e_sandbox.sql`](../ambiente/02_acessos_e_sandbox.sql)) e remoção dos dashboards/agents da pasta |
| **Política clara** | Em produção, a criação continua com o time de dados |

## Opções

| Opção | Como fica no treinamento | Prós | Contras |
|---|---|---|---|
| **A · Só demonstração** (proposta atual) | Instrutor cria; participantes consultam | Atende à restrição sem ajustes | Aprendizado mais teórico |
| **B · Criação em sandbox** | Lab 3B: participantes criam um dashboard simples; Lab 4B: criam um Genie Agent sobre dados fictícios | Entendimento prático; reforça a validação | Exige ambiente e grupo temporário |
| **C · Turma piloto** | Opção B só para um grupo pequeno de analistas-referência | Testa o modelo com risco menor | Nem todos os analistas praticam |

Na opção B, **a agenda não muda**: o Lab 3 Parte B e o Lab 4 passo 5 trocam a demonstração por prática no sandbox.

### O que os participantes fazem na opção B

- **Lab 3B (dashboard):** seguir a [versão curta](../ambiente/dashboard-construcao.md#5-versão-curta-para-a-demo-ao-vivo-8-min) do roteiro do dashboard, salvando na pasta do sandbox, **sem publicar para outros**.
- **Lab 4B (Genie Agent):** criar um agent com `posicao_credito_mensal`, `cooperados` e `cooperativas`; perguntar *"Qual o percentual de cooperados inadimplentes?"*; acrescentar a instrução *"atual = último fechamento; inadimplente = atraso > 90 dias por cooperado, sobre tomadores"*; perguntar de novo e comparar o SQL.

## Texto sugerido para a Ailos

> Entendemos a preocupação de não termos usuários criando objetos em produção. Como alternativa, propomos que, apenas durante o treinamento, os participantes criem um dashboard simples e um Genie Agent em um ambiente isolado, somente com dados fictícios, com acesso temporário e remoção dos objetos ao final da sessão. O objetivo não é habilitar a criação no dia a dia, e sim garantir que os analistas entendam como esses objetos funcionam, condição importante para validarem as respostas do Genie One, conforme o modelo definido para os usuários de negócio. Se preferirem, podemos começar com uma turma piloto de analistas-referência.
