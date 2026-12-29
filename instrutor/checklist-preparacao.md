# Checklist de preparação

Status: ⬜ pendente · 🟨 em andamento · ✅ ok

## Responsabilidades

| Status | Item | Responsável | Observação |
|---|---|---|---|
| ⬜ | Perfil **Consumer** para todos os participantes | Ailos (plataforma) | Testar o acesso antes do dia |
| ⬜ | Genie Agent(s) do treinamento compartilhados com os participantes (CAN RUN) | Ailos + Databricks | Agent com dados fictícios; ver [`ambiente/`](../ambiente/README.md) |
| ⬜ | Definições de negócio no Genie Agent: *cooperado ativo, inadimplente, cartão ativo, data de admissão, cooperativa* | Ailos (dados) | Sem isso, as perguntas de exemplo podem ter respostas inconsistentes |
| ⬜ | Testar as 4 perguntas de exemplo e suas variações | Databricks + Ailos | Podem virar o conjunto de perguntas de referência (benchmarks) do agent |
| ⬜ | Permissões nos dados reais para os 15 min de exploração | Ailos (governança) | Confirmar quais dados cada turma vê |
| ⬜ | Canal oficial para encaminhar hipóteses ao time de dados | Ailos | Citar no Bloco 7 |
| ⬜ | Aviso de caráter exploratório nas instruções do Genie Agent | Ailos + Databricks | Texto sugerido em [`ambiente/genie-agent-configuracao.md`](../ambiente/genie-agent-configuracao.md) |
| ⬜ | Skill compartilhada `/explorar-cooperados` com definições e aviso exploratório | Ailos (dados) + Databricks | Publicar e compartilhar antes; ver [`ambiente/skill-explorar-cooperados/`](../ambiente/skill-explorar-cooperados/SKILL.md) |
| ⬜ | Confirmar se o perfil Consumer permite criar skills e agendamentos | Databricks + Ailos (plataforma) | Se não permitir, o Bloco 5b vira só demonstração |
| ⬜ | Política de uso de agendamentos (quem pode criar, quais temas, se pode encaminhar o e-mail) | Ailos (governança) | Os agendamentos também contam no uso do Genie |

## Pontos a confirmar com a Ailos

| Status | Ponto | Decisão |
|---|---|---|
| ⬜ | 1. Nome real ou fictício da "cooperativa X" nos exemplos | Proposta: **Cooperativa Vale Verde** (fictícia) |
| ⬜ | 2. Definições oficiais de **inadimplente**, **cooperado ativo** e **cartão ativo** | Propostas em [`genie-agent-configuracao.md`](../ambiente/genie-agent-configuracao.md) |
| ⬜ | 3. Canal e processo para levar uma hipótese ao time de dados | |
| ⬜ | 4. Formato das turmas (presencial/online), número de participantes e datas | |
| ⬜ | 5. Quais dados reais cada turma vai explorar nos 15 minutos finais | |
| ⬜ | 6. Usuários de negócio poderão criar agendamentos ou só usar skills compartilhadas? | |

## Campos a preencher nos materiais

Os campos destacados em amarelo no deck e no guia de bolso:

- [ ] Endereço oficial do Genie One (deck slide 8, guia de bolso)
- [ ] Canal oficial de hipóteses (deck slide 28, guia de bolso)
- [ ] Nome do instrutor (deck slide 1)
- [ ] Link da pesquisa de satisfação (deck slide 30)
- [ ] Link deste material de apoio (deck slide 30)
- [ ] Dados reais disponíveis para a turma (deck slide 27)
