# Ambiente do treinamento (dados fictícios + Genie Agent + skill)

Tudo o que o time de dados/plataforma precisa preparar **antes** da turma.

| Arquivo | Para quê |
|---|---|
| [`gerar_dados.py`](gerar_dados.py) | Gera os CSVs fictícios (só biblioteca padrão do Python) |
| [`dados/`](dados) | CSVs já gerados com `--seed 42` (os números do gabarito batem com eles) |
| [`01_criar_tabelas.sql`](01_criar_tabelas.sql) | Cria schema, volume e tabelas com comentários e chaves |
| [`02_consultas_gabarito.sql`](02_consultas_gabarito.sql) | Consultas de referência das 4 missões (gabarito e SQL de exemplo do agent) |
| [`genie-agent-configuracao.md`](genie-agent-configuracao.md) | Instruções, sinônimos, joins, perguntas sugeridas e benchmarks do Genie Agent |
| [`skill-explorar-cooperados/SKILL.md`](skill-explorar-cooperados/SKILL.md) | Skill compartilhada `/explorar-cooperados` para o Bloco 5b |

## Modelo de dados

```
cooperativas (5) ──< postos_atendimento (30)
      │                     │
      └────────< cooperados (12.000) >──────┘
                    │            │
          cartoes (9.294)   posicao_credito_mensal
                            (12 fechamentos · 5.090 contratos)
```

- **Cadastro e cartões** vão até **28/12/2026**.
- **Crédito** tem fechamentos mensais de **31/12/2025 a 30/11/2026**.
- Há uma leve **piora da inadimplência no 2º semestre de 2026** e uma **desaceleração das admissões em nov/dez**, de propósito, para os exercícios de hipótese.
- Nenhum dado é real: cooperativas, postos e cooperados são inventados; não há CPF nem nome.

## Passo a passo

1. **(Opcional) Regerar os dados**
   ```bash
   python3 gerar_dados.py              # semente 42 (bate com o gabarito)
   python3 gerar_dados.py --seed 7     # outra semente → recalcule o gabarito com 02_consultas_gabarito.sql
   ```
2. **Criar as tabelas**: abra `01_criar_tabelas.sql` no SQL Editor, rode até o `CREATE VOLUME`, envie os CSVs de `dados/` para o volume e rode o restante.
3. **Conferir**: rode `02_consultas_gabarito.sql` e compare com o [gabarito](../instrutor/gabarito.md).
4. **Criar o Genie Agent** seguindo [`genie-agent-configuracao.md`](genie-agent-configuracao.md) e compartilhar com o grupo da turma (CAN RUN).
5. **Dar acesso aos dados**: `USE CATALOG` + `USE SCHEMA` + `SELECT` no schema para o grupo da turma.
   ```sql
   GRANT USE CATALOG ON CATALOG treinamento TO `grupo-treinamento-genie-one`;
   GRANT USE SCHEMA, SELECT ON SCHEMA treinamento.genie_one_ficticio TO `grupo-treinamento-genie-one`;
   ```
6. **Publicar a skill** `/explorar-cooperados`: no Genie One, crie uma skill com o conteúdo de `SKILL.md` e compartilhe com o grupo da turma.
7. **Testar com um usuário Consumer** (não com admin): as 4 missões, a skill e, se permitido, um agendamento.
