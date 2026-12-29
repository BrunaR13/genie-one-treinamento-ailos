# Guia do instrutor: Treinamento 3 · Avançado

**Público:** analistas, engenheiros e cientistas de dados que constroem no workspace (não admins) · **Duração:** 4h (+ 3h opcionais de hackathon) · **Acesso:** Workspace access

Acompanha o [deck](../deck/index.html) (26 slides; **N** mostra as notas). Roteiro dos participantes: [labs/roteiro.md](../labs/roteiro.md). Gabarito: [gabarito.md](gabarito.md).

> **Dois fios condutores:** (1) **regras de uso seguro**, apresentadas na abertura e repetidas em cada lab: o treinamento não incentiva nenhuma prática que leve dados não anonimizados para o Databricks; (2) **este público constrói** o que os Treinamentos 1 e 2 consomem, por isso vem **primeiro** na sequência.

> **Ritmo:** mais rápido que T1 e T2. Conceitos básicos entram como recapitulação; o tempo vai para prática e recursos novos.

---

## Antes do dia

- [ ] [Checklist de preparação](checklist-preparacao.md) com status ✅
- [ ] Ambientes do T1 e do T2 criados; rodar `ambiente/01_base_consolidada_e_metric_view.sql`
- [ ] Notebooks de `notebooks/` importados em `/Workspace/Shared/Treinamento-WS3/` (só leitura para a turma)
- [ ] Rodar o notebook do Lab 4 inteiro em serverless e anotar a acurácia da IA no gabarito
- [ ] Testar um visual data prep no Designer com um usuário do grupo (confirmar que **importar arquivos** está bloqueado ou fora de alcance)
- [ ] Confirmar com a governança a **redação oficial das regras** (slide 2)
- [ ] Skill `/explorar-cooperados` publicada (demo do Lab 3D)

## Roteiro por bloco

### Abertura (0:00–0:15) · slides 1–5
- Slide 2: **ler as 5 regras em voz alta.** Elas reaparecem em cada abertura de lab e no slide 25.
- Slide 3: este público vem antes de T1 e T2 porque mantém agents, Metric Views e skills.
- Slide 5: novidades, 1 frase por recurso.

### Lab 1 · Genie One completo (0:15–0:50) · slides 6–7
- **A (10 min):** as 4 perguntas do T1, em ritmo rápido. Foco em ler o SQL gerado.
- **B (15 min):** skill pessoal `resumo-cooperativa`, compartilhar e instalar, agendamento + rodar agora.
- **C (10 min):** execução de código, com a projeção de ativos. Discutir a diferença entre métodos (≈10.803 × ≈10.577 em mar/27).

### Lab 2 · Genie Code (0:50–1:35) · slides 8–11
- **A (15 min):** EDA com `@tabela`; insistir na **aprovação manual**.
- **B (15 min):** notebook com 3 erros. Deixe a turma achar o erro 1 (quebra) sozinha; dê a dica "confira com 10.424" para os silenciosos.
- **C (15 min):** instruções, skill e agendamentos de `genie-code/`. Fechar com a discussão sobre padrões da Ailos e **anotar as sugestões** para o time de plataforma.

### Intervalo (1:35–1:50) · slide 12

### Lab 3 · Camada semântica (1:50–2:35) · slides 13–16
- **A (10 min):** Metric View no sandbox. Quem travar no YAML copia o `mv_indicadores_ref`.
- **B (15 min):** Genie Agent, seguindo o ciclo de benchmarks de [curadoria.md](../genie-agent/curadoria.md): sem instruções → com instruções → com exemplos.
- **C (15 min):** dashboard + publicação + alerta (> 4% dispara).
- **D (5 min):** demo da skill `/explorar-cooperados`: "vocês serão os donos dela".

### Lab 4 · AI Functions em escala (2:35–3:05) · slides 17–18
- Notebook do Lab 4. Destaque o passo 3 (acurácia na amostra rotulada) e o passo 4 (só os 42 "Outros").
- **Ponto de atenção** do DBR 17.3 / 15/01/2027.

### Lab 5 · Lakeflow Designer (3:05–3:45) · slides 19–21
- [roteiro-lab5.md](../designer/roteiro-lab5.md). Erro comum: juntar `cartoes` sem agregar e duplicar linhas.
- Fechar o ciclo: trocar a fonte da Metric View e rodar os benchmarks de novo.
- **Lembrar:** importar arquivos no Designer está fora do escopo.

### Governança e fechamento (3:45–4:00) · slides 22–26
- [demo-governanca.md](../governanca/demo-governanca.md): MCP, upload, permissões, AI Gateway (≈10 min).
- Fechamento: o papel deste público (slide 24), as regras de novo (slide 25), o briefing do hackathon (slide 26).

## Plano B

| Problema | O que fazer |
|---|---|
| Genie Code indisponível para algum participante | Dupla com quem tem; conferir entitlement e região |
| Metric View com erro de YAML | Copiar `mv_indicadores_ref` e alterar só o nome |
| AI Functions falham em cluster clássico | Trocar para serverless ou DBR 17.3+ |
| Designer não disponível no workspace | Fazer o Lab 5 em notebook com Genie Code (mesma lógica do `base_cooperados_ref`) e mostrar o Designer só como demo |
| Falta de tempo | Encurtar Lab 2C e Lab 4 passo 5 (`ai_query`) |

## Limpeza (depois da sessão)

Parte D de [`02_acessos_e_sandbox.sql`](../ambiente/02_acessos_e_sandbox.sql) + apagar jobs do Lab 5, agendamentos (Genie One e Genie Code), alertas, dashboards e Genie Agents da pasta do treinamento.
