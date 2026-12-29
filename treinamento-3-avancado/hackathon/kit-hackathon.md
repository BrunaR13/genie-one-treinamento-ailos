# Mini hackathon · "Cooperativa Fictícia Vale Verde"

**Opcional · 3h · em outra sessão** · equipes de 3 a 4 pessoas · público do Treinamento 3

| Horário | Bloco | Duração |
|---|---|---|
| 0:00 – 0:10 | Briefing: cenário, dados e missões | 10 min |
| 0:10 – 2:00 | Hackathon em equipes | 1h50 |
| 2:00 – 3:00 | Apresentações (5 min por equipe), placar e premiação | 1h |

## Regras

1. **Só dados fictícios** do catálogo `treinamento` (formato 1) ou **dados que já estão no Databricks e anonimizados** (formato 2).
2. **Soluções que dependam de upload de arquivos ou de conectores externos não são aceitas.** Isso entra no critério de avaliação (eliminatório).
3. Tudo é criado em `treinamento.ws3_sandbox` com o prefixo da equipe (ex.: `eq1_`), e os objetos de workspace em `/Workspace/Shared/Treinamento-WS3/Hackathon/<equipe>`.
4. Sem compartilhar nada fora da equipe e do júri.
5. Objetos removidos ao final.

## Formato 1 · Cenário fictício (padrão)

> A diretoria da **Cooperativa Vale Verde** notou que a inadimplência subiu no 2º semestre de 2026 e que as admissões caíram em novembro. Ela quer entender o que está acontecendo e ter um jeito de acompanhar isso toda semana, sem depender de planilhas.

### Missões

| # | Missão | Recurso | Pontos |
|---|---|---|---|
| 1 | **Diagnóstico:** com o Genie Code, um notebook que explique a alta da inadimplência na Vale Verde (por modalidade, PF/PJ, posto) e a queda de admissões em novembro | Genie Code | 20 |
| 2 | **Preparação:** no Lakeflow Designer, uma tabela de "carteira por posto" (saldo, tomadores, inadimplentes por posto e fechamento) a partir das tabelas governadas | Lakeflow Designer | 15 |
| 3 | **Métrica oficial:** uma Metric View sobre a tabela da missão 2, com pelo menos 4 medidas e comentários | Metric View | 15 |
| 4 | **Voz do cooperado:** classificar os atendimentos da Vale Verde com AI Functions, medir a qualidade na amostra rotulada e cruzar o motivo com inadimplência | AI Functions | 15 |
| 5 | **Autoatendimento:** um Genie Agent curado sobre a Metric View, com instruções, 3 exemplos de SQL e **benchmarks** (nota mínima 80%) | Genie Agent | 20 |
| 6 | **Acompanhamento:** dashboard publicado + alerta (inadimplência da Vale Verde acima de um limite) ou agendamento semanal | Dashboard / alerta | 15 |
| ⭐ | **Bônus:** uma skill compartilhada para o Genie One que padronize a resposta sobre a carteira por posto | Skill | +5 |

### Critérios de avaliação (júri)

| Critério | Peso |
|---|---|
| **Uso seguro** (sem upload, sem conectores, só sandbox) | **Eliminatório** |
| Correção dos números (conferidos com o gabarito do júri) | 30% |
| Qualidade da curadoria (instruções, definições, benchmarks) | 25% |
| Clareza da história para a diretoria (apresentação de 5 min) | 25% |
| Reaproveitamento (código no Git, job agendado, Metric View como fonte única) | 20% |

### Números de apoio ao júri (dados fictícios, `--seed 42`)

- Inadimplência da Vale Verde no fechamento de 30/11/2026: **38 de 1.030 tomadores = 3,69%**.
- Total do sistema: 2,93% (dez/25) → **4,04%** (nov/26), com alta a partir de set/26.
- Admissões da Vale Verde em 2026: ago 64 · set 45 · out 42 · **nov 20** · dez 47.
- Recalcular outros números com `ferramentas/calcular_gabarito*.py` ou o SQL do gabarito.

## Formato 2 · Caso de uso real da Ailos

Permitido **desde que** use apenas dados que **já estão no Databricks e anonimizados**, sem trazer dados novos de outros ambientes.

- Cada equipe apresenta o caso ao júri **antes** de começar (5 min), indicando as tabelas que vai usar.
- O time de governança aprova as tabelas.
- As missões seguem a mesma estrutura (diagnóstico, preparação, métrica, IA, agent, acompanhamento), adaptadas ao caso.
- Os critérios são os mesmos, com "correção" avaliada pelo dono do dado.

## Placar

| Equipe | M1 (20) | M2 (15) | M3 (15) | M4 (15) | M5 (20) | M6 (15) | Bônus (5) | Júri (%) | Total |
|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | |

**Total sugerido:** pontos das missões (até 100) × nota do júri (0–1). Uso inseguro = desclassificação.
