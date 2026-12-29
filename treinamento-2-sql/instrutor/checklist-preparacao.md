# Checklist de preparação: Treinamento 2

Status: ⬜ pendente · 🟨 em andamento · ✅ ok

## Acessos e preparação

| Status | Item | Responsável | Observação |
|---|---|---|---|
| ⬜ | Entitlements **Consumer + Databricks SQL access** para os participantes (grupo `treinamento-ws2`) | Ailos (plataforma) | Ver o [ponto de atenção](#ponto-de-atenção-sobre-os-acessos) |
| ⬜ | SQL warehouse **dedicado ou com limite** para o treinamento (Serverless/Pro) | Ailos (plataforma) | Evita concorrência com produção; AI Functions não rodam no Classic |
| ⬜ | Catálogo/schema com dados fictícios (ambiente do T1 + `atendimentos`) | Databricks + Ailos | [ambiente/README.md](../ambiente/README.md). Leitura para os participantes |
| ⬜ | `atendimentos_classificados` gerada uma vez pelo instrutor | Databricks | Evita 30 pessoas rodando IA em tudo |
| ⬜ | Metric Views `mv_cooperados` e `mv_credito` | Databricks | Criadas antes, pelo instrutor |
| ⬜ | Dashboard publicado e compartilhado | Databricks | [dashboard-construcao.md](../ambiente/dashboard-construcao.md) |
| ⬜ | Alerta de demonstração criado | Databricks | Consulta no fim do `gabarito.sql` |
| ⬜ | Genie Agent de exemplo com definições (**Cooperados (Treinamento)**) + agent **sem curadoria** | Databricks + Ailos | Usados no Lab 4 |
| ⬜ | Divergência proposital do Lab 4 testada | Databricks | Testar na véspera nos dois agents |
| ⬜ | AI Functions liberadas para os participantes no warehouse do treinamento | Ailos (plataforma) | Confirmar região/Foundation Model APIs |
| ⬜ | (Opção B/C) sandbox, pasta de workspace e grupo temporário | Ailos (plataforma) + Databricks | `02_acessos_e_sandbox.sql`, partes B e C |
| ⬜ | (Opção B/C) limpeza agendada para depois da sessão | Ailos (plataforma) | Parte C do script |

## Ponto de atenção sobre os acessos

Pela documentação, o entitlement **Databricks SQL access** é justamente o que dá permissão para **criar** dashboards, queries e Genie Agents. O **Consumer access** só permite ver e rodar o que foi compartilhado. Ou seja, dar SQL access e esperar que o usuário não crie esses objetos **não depende do entitlement**, e sim de outros controles: permissões de dados, permissões de pasta, regras de compartilhamento e política de uso.

## Decisão sobre a parte de criação

Detalhes e texto sugerido para a Ailos: [proposta-criacao-controlada.md](proposta-criacao-controlada.md).

| Opção | Como fica no treinamento |
|---|---|
| **A · Só demonstração** (atual) | Instrutor cria; participantes consultam |
| **B · Criação em sandbox** | Lab 3B: participantes criam um dashboard simples; Lab 4B: criam um Genie Agent sobre dados fictícios |
| **C · Turma piloto** | Opção B só para um grupo pequeno de analistas-referência |

Na opção B a agenda não muda: o Lab 3 Parte B e o Lab 4 passo 5 trocam a demonstração por prática no sandbox.

## Pontos a confirmar com a Ailos

| Status | Ponto | Decisão |
|---|---|---|
| ⬜ | 1. Como será garantida a restrição de criação para quem receber Databricks SQL access | |
| ⬜ | 2. Qual opção (A, B ou C) será adotada para a parte de criação | |
| ⬜ | 3. Se haverá schema de treinamento com dados fictícios e grupo temporário de acesso | |
| ⬜ | 4. Se as AI Functions podem ser usadas pelos participantes no warehouse do treinamento | |
| ⬜ | 5. Quais Metric Views e dashboards oficiais já existem para usar como exemplo | |
| ⬜ | 6. Canal de suporte para citar no fechamento | |
| ⬜ | 7. Formato das turmas, número de participantes e datas | |

## Campos a preencher nos materiais

- [ ] Nome do instrutor (deck slide 1)
- [ ] Warehouse do treinamento (roteiro dos labs)
- [ ] Opção A/B/C (deck slide 20)
- [ ] Canal de suporte e link da pesquisa (deck slide 26, cola do analista)
