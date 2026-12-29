# CLAUDE.md: contexto e histórico do projeto

Este repositório guarda o **material de apoio do Treinamento 1 de Genie One** para usuários de negócio da Ailos (perfil Consumer, sem SQL, 2h15). Use este arquivo para retomar o trabalho e ajustar os materiais quando chegarem as informações do cliente.

> ⚠️ **O repositório é PÚBLICO.** Nunca suba nomes reais de tabelas ou Genie Agents internos, números da Ailos, o gabarito preenchido da v2, nomes de pessoas do cliente ou qualquer dado de cooperado. Informação real vai numa **cópia interna** (Drive/SharePoint) ou em notas locais fora do repositório.

---

## Origem

- A base é o PDF **"Plano de Treinamento — Genie One para Usuários de Negócio (Ailos)"**, que fica fora do repositório, na pasta local `Treinamentos/`. Ele define a agenda, os blocos, as 4 missões, a regra de ouro, a preparação e os pontos a confirmar.
- A seção "Materiais de apoio" do PDF pedia: deck, guia de bolso, roteiro do hands-on e banco de perguntas. Também foi criado o que a seção "Preparação" do PDF implicava: ambiente fictício, configuração do Genie Agent, skill, gabarito, checklist e templates.
- Contexto: encerramento do projeto de anonimização e da migração do Denodo para o Databricks. Nomes novos: Databricks One virou **Genie One**; Genie Spaces viraram **Genie Agents**.

## Histórico

| Data | O que foi feito |
|---|---|
| 2026-12-29 | **v1 (dados fictícios)** criada na raiz: deck (30 slides), guia de bolso, roteiro, banco de perguntas, guia do instrutor, gabarito, checklist, templates e ambiente (gerador de dados, SQL, Genie Agent, skill). Repositório criado privado. |
| 2026-12-29 | Repositório tornado **público** a pedido da autora. GitHub Pages ainda **não** foi ativado. |
| 2026-12-29 | **v2 (dados reais, rascunho)** criada em `versao-dados-reais/`, para o caso de o hands-on usar os Genie Agents já existentes no ambiente da Ailos. Contém só os materiais que mudam. |
| 2026-12-29 | Este `CLAUDE.md` e a pasta `ferramentas/` criados para guardar o histórico e os scripts. |

## Decisões tomadas (e por quê)

- **Duas versões em paralelo**: ainda não se sabe se a Ailos vai usar dados fictícios ou os agents reais. A v2 tem só os arquivos que mudam; o que é igual (pesquisa de satisfação, por exemplo) aponta para a v1.
- **Cooperativa fictícia "Cooperativa Vale Verde"** como "cooperativa X" da v1. As outras são Serra Azul, Rio Claro, Litoral Sul e Campos Gerais. Nenhuma existe.
- **Definições propostas** (até a Ailos confirmar):
  - cooperado ativo: admitido até D e não desligado até D;
  - inadimplente: algum contrato com atraso > 90 dias no último fechamento; % padrão sobre tomadores de crédito;
  - cartão ativo: situação = "Ativo".
- **Dados fictícios com "histórias" de propósito**: leve piora da inadimplência no 2º semestre de 2026 e desaceleração das admissões em nov/dez. Servem ao exercício de hipótese (Missão 4 e Bloco 7).
- **Datas dos dados fictícios**: cadastro e cartões até 28/12/2026; fechamentos de crédito de 31/12/2025 a 30/11/2026. Ensina que "atualmente" é o último fechamento, não hoje.
- **Na v2 o gabarito vira modelo a preencher na véspera**, com um usuário Consumer de teste. Números reais mudam com a atualização dos dados e com a permissão de cada um.
- **A v2 ganhou um slide novo (9) de cuidados com dados reais**: só perguntas agregadas, não copiar/fotografar, diferenças por permissão, dados que se atualizam. Por isso o deck v2 tem 31 slides e a numeração do guia do instrutor v2 é deslocada em +1 a partir do slide 9.
- **Campos a preencher** ficam entre colchetes (`[Cooperativa X]`), destacados em amarelo no HTML (classe CSS `.pendente`).

## Estrutura

```
/                          v1 · dados fictícios
├── index.html             página inicial (GitHub Pages) com links para v1 e v2
├── deck/index.html        deck HTML autocontido (← → navega, N notas, F tela cheia, P PDF)
├── guia-de-bolso/         1 página A4 (HTML imprimível)
├── hands-on/              roteiro.md (4 missões) e banco-de-perguntas.md
├── instrutor/             guia-do-instrutor.md, gabarito.md, checklist-preparacao.md
├── templates/             registro-de-hipotese.md, pesquisa-satisfacao.md
├── ambiente/              gerar_dados.py, dados/*.csv (seed 42), 01_criar_tabelas.sql,
│                          02_consultas_gabarito.sql, genie-agent-configuracao.md,
│                          skill-explorar-cooperados/SKILL.md
├── versao-dados-reais/    v2 · Genie Agents reais (mesma estrutura, só o que muda)
│   ├── instrutor/gabarito-modelo.md        (substitui o gabarito.md)
│   └── ambiente/preparacao-genie-agents.md (substitui o ambiente fictício)
└── ferramentas/           scripts de apoio (ver abaixo)
```

## Pendências com o cliente

Vêm dos "Pontos a confirmar" do PDF e da v2:

1. **v1 ou v2?** Dados fictícios ou Genie Agents reais.
2. **Quais Genie Agents** serão usados (v2), e se algum cruza cadastro + cartões (Missão 3). Se nenhum cruzar, a Missão 3 vai pelo chat geral.
3. **Cooperativa dos exemplos**: na v2, precisa ser uma que todos da turma enxerguem.
4. **Definições oficiais** de inadimplente, cooperado ativo e cartão ativo.
5. **Canal oficial** para levar hipóteses ao time de dados.
6. **Endereço oficial** do Genie One.
7. **Formato das turmas** (presencial/online), número de participantes, datas; turmas mistas ou por cooperativa.
8. **Dados reais** que cada turma explora no Bloco 6.
9. Se o perfil **Consumer pode criar skills e agendamentos**. Se não puder, o Bloco 5b vira só demonstração.
10. **Política de uso de dados** (LGPD/classificação) para citar no slide 9 da v2, e política de agendamentos.
11. Nome do instrutor, link da pesquisa de satisfação, link do material.
12. Ativar ou não o **GitHub Pages**.

## Como ajustar quando chegar informação do cliente

### Onde está cada campo a preencher

| Campo | Onde aparece |
|---|---|
| `[Cooperativa X]` / `[sua cooperativa]` | v2: deck, guia de bolso, roteiro, banco de perguntas, guia do instrutor, gabarito-modelo, registro de hipótese |
| `[Genie Agent de Cooperados]`, `[...de Crédito]`, `[...de Cartões]`, `[Genie Agent que tenha cadastro + cartões]` | v2: deck (slides 8, 9, 19, notas das missões), roteiro, banco de perguntas, preparacao-genie-agents, skill, guia de bolso (`[Cooperados]`, `[Crédito]`) |
| `[endereço oficial ...]` | deck slide 8 e guia de bolso (v1 e v2) |
| `[canal oficial]` / `[canal definido pela Ailos]` | deck slide de "Da hipótese à validação", guia de bolso, registro de hipótese (v1 e v2) |
| `[nome]`, `[link]`, `[link do repositório / site]` | deck slides 1 e final (v1 e v2) |
| `[confirmar com a governança]` / `[lista de agents]` | deck slide "Agora é com os seus dados" (v1 / v2) |
| `[política da Ailos]` | deck v2 slide 9 (notas) |
| `[definição oficial Ailos, ...]` | v2: preparacao-genie-agents.md e skill |
| Definições propostas (texto corrido) | v1: genie-agent-configuracao.md, skill, gabarito.md, notas do deck |

Para listar todos de novo: `grep -rnoE '\[[^]]*(Genie Agent|Cooperativa X|oficial|canal|link|nome|política|lista de agents)[^]]*\]' --include=*.md --include=*.html .`

### Regras para os ajustes

- **Informação pública, ou que pode ser pública** (formato da turma, se o Consumer pode criar skills, estrutura da agenda): pode ser ajustada direto aqui.
- **Informação interna do cliente** (nomes de agents, tabelas, números, definições internas, canal com e-mail/nomes): preencha numa **cópia interna** dos materiais. Aqui, no máximo, troque o texto do placeholder por algo genérico.
- Se a decisão for **só v1** ou **só v2**, não apague a outra sem confirmar com a autora.
- Ao mudar a **numeração de slides**, atualize o guia do instrutor da mesma versão (ele cita números de slide) e a tabela acima.
- Ao mudar uma **definição de negócio na v1**, mantenha alinhados: `ambiente/genie-agent-configuracao.md`, `ambiente/skill-explorar-cooperados/SKILL.md`, `instrutor/gabarito.md`, `02_consultas_gabarito.sql` e as notas do deck. Depois recalcule o gabarito.
- **Deck v2**: foi gerado a partir do deck v1 por `ferramentas/gerar_deck_v2.py`. Se mudar algo **comum** às duas versões no v1 e o v2 ainda não tiver sido editado à mão, dá para regenerar. Se o v2 já foi editado, edite os dois à mão.
- O tom dos textos segue o PDF: português do Brasil, frases curtas, sem jargão técnico para o participante.

### Validações depois de editar

- **Deck**: abra no navegador e rode `ferramentas/verificar_layout.js` no console. Nenhum slide deve passar de ~690 px.
- **Guia de bolso**: precisa caber em **1 página A4**. Altura ≤ 297 mm (snippet no fim do `verificar_layout.js`). Hoje: v1 ≈ 277 mm, v2 ≈ 291 mm, ou seja, a v2 tem pouca folga.
- **Dados fictícios / gabarito (v1)**: se regenerar os dados com outra semente, rode `python3 -I ferramentas/calcular_gabarito.py ambiente/dados` (e `..._extras.py`) e atualize `instrutor/gabarito.md`, as notas das missões no deck e os slides 11/17.
- **SQL**: `01_criar_tabelas.sql` e `02_consultas_gabarito.sql` **ainda não foram executados num workspace**. Os números do gabarito vêm do cálculo em Python sobre os CSVs. Rode e compare antes da primeira turma.

## Ferramentas

| Script | Para quê |
|---|---|
| `ambiente/gerar_dados.py` | Gera os CSVs fictícios (`--seed 42` é o padrão e bate com o gabarito) |
| `ferramentas/calcular_gabarito.py` | Missões 1–4 a partir dos CSVs |
| `ferramentas/calcular_gabarito_extras.py` | Demo, desafios extras e números auxiliares |
| `ferramentas/gerar_deck_v2.py` | Deck v2 a partir do v1 (substituições exatas; sobrescreve o v2) |
| `ferramentas/verificar_layout.js` | Checagem de layout do deck e do guia de bolso no navegador |

## Git / GitHub

- Conta: **BrunaR13** (GitHub pessoal), repositório `BrunaR13/genie-one-treinamento-ailos`, branch `main`.
- Mensagens de commit em português, terminando com `Co-authored-by: Isaac <no-reply@databricks.com>`.
- Os hooks de pre-commit da Databricks fazem varredura de segredos. Mesmo assim, confira se não há dado do cliente antes de cada push, porque o repositório é público.
