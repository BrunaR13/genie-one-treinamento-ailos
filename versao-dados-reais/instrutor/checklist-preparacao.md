# Checklist de preparação (versão dados reais)

Status: ⬜ pendente · 🟨 em andamento · ✅ ok

Em relação à versão com dados fictícios, **sai** a criação do ambiente fictício e **entram** o levantamento dos Genie Agents existentes, a revisão de permissões e mascaramento, e o gabarito preenchido na véspera.

## Responsabilidades

| Status | Item | Responsável | Observação |
|---|---|---|---|
| ⬜ | Perfil **Consumer** para todos os participantes | Ailos (plataforma) | Testar o acesso antes do dia |
| ⬜ | **Levantamento dos Genie Agents** disponíveis e escolha de um agent por missão | Ailos (dados) + Databricks | Usar o [roteiro de preparação](../ambiente/preparacao-genie-agents.md) |
| ⬜ | Agents do treinamento **compartilhados** com o grupo da turma (CAN RUN) | Ailos (dados) | Conferir com um usuário de teste de cada perfil |
| ⬜ | **Permissões e mascaramento** revisados para o perfil da turma | Ailos (governança) | CPF, nome e outros dados pessoais devem aparecer mascarados para quem não pode ver |
| ⬜ | Definições de negócio nas instruções dos agents: *cooperado ativo, inadimplente, cartão ativo, data de admissão, cooperativa* | Ailos (dados) | Se faltarem, as missões vão gerar respostas inconsistentes. Texto sugerido no [roteiro de preparação](../ambiente/preparacao-genie-agents.md#3-instruções-a-acrescentar-nos-agents) |
| ⬜ | Aviso de caráter exploratório nas instruções dos agents | Ailos + Databricks | Afeta o uso fora do treinamento também; validar com o dono de cada agent |
| ⬜ | Testar as 4 missões e o banco de perguntas nos agents reais | Databricks + Ailos | Remover do banco as perguntas que os dados não suportam |
| ⬜ | **Gabarito da turma** preenchido na véspera, com usuário Consumer | Ailos (dados) + instrutor | [Modelo](gabarito-modelo.md). Guardar internamente, **não** no repositório público |
| ⬜ | Benchmarks das 4 missões cadastrados nos agents | Ailos (dados) | Aproveitar o gabarito como resposta esperada |
| ⬜ | Skill compartilhada `/explorar-cooperados` apontando para os agents reais | Ailos (dados) + Databricks | [Modelo da skill](../ambiente/skill-explorar-cooperados/SKILL.md) |
| ⬜ | Confirmar se o perfil Consumer permite criar skills e agendamentos | Databricks + Ailos (plataforma) | Se não permitir, o Bloco 5b vira só demonstração |
| ⬜ | Política de uso de agendamentos (quem pode criar, quais temas, se pode encaminhar o e-mail) | Ailos (governança) | Com dados reais isso é ainda mais importante |
| ⬜ | Orientação de uso de dados (LGPD, classificação da informação) para citar no slide 9 | Ailos (governança / segurança) | |
| ⬜ | Canal oficial para encaminhar hipóteses ao time de dados | Ailos | Citar no Bloco 7 |
| ⬜ | Uso do Genie: estimar o volume extra (25–30 pessoas × ~20 perguntas) | Ailos (plataforma) | O warehouse dos agents vai receber carga concentrada durante a turma |

## Pontos a confirmar com a Ailos

| Status | Ponto | Decisão |
|---|---|---|
| ⬜ | 1. Qual cooperativa usar como `[Cooperativa X]` nos exemplos (todos da turma enxergam?) | |
| ⬜ | 2. Definições oficiais de **inadimplente**, **cooperado ativo** e **cartão ativo**, e se já estão nos agents | |
| ⬜ | 3. Canal e processo para levar uma hipótese ao time de dados | |
| ⬜ | 4. Formato das turmas (presencial/online), número de participantes e datas | |
| ⬜ | 5. Quais Genie Agents cada turma vai usar | |
| ⬜ | 6. Usuários de negócio poderão criar agendamentos ou só usar skills compartilhadas? | |
| ⬜ | 7. Turmas mistas (várias cooperativas) ou por cooperativa? Afeta o que cada um vê e o gabarito | |
| ⬜ | 8. Existe algum agent que cruze cadastro e cartões (Missão 3)? Se não, a missão usa o chat geral | |

## Campos a preencher nos materiais

Campos destacados em amarelo no [deck](../deck/index.html) e no [guia de bolso](../guia-de-bolso/index.html), e entre colchetes nos `.md`:

- [ ] Nomes dos Genie Agents: `[Genie Agent de Cooperados]`, `[Genie Agent de Crédito]`, agent de cartões
- [ ] `[Cooperativa X]`
- [ ] Endereço oficial do Genie One
- [ ] Canal oficial de hipóteses
- [ ] Política de uso de dados da Ailos (deck slide 9, notas)
- [ ] Nome do instrutor, link da pesquisa e link do material

> **Dica:** como o repositório é público, preencha os nomes reais numa **cópia interna** dos materiais, não aqui.
