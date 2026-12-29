# Checklist de preparação: Treinamento 3

Status: ⬜ pendente · 🟨 em andamento · ✅ ok

## Preparação e controles recomendados

| Status | Item | Responsável | Observação |
|---|---|---|---|
| ⬜ | Catálogo/schema de treinamento com dados fictícios (cooperados, cartões, inadimplência, textos) | Databricks + Ailos | Base de todos os labs: ambientes T1 + T2 + `01_base_consolidada_e_metric_view.sql` |
| ⬜ | Permissão de criação **apenas** no schema de treinamento (`ws3_sandbox`) | Ailos (plataforma) | Labs 2 a 5 · `02_acessos_e_sandbox.sql` |
| ⬜ | Configuração de **upload de dados pela interface** conforme a política da Ailos | Ailos (admin) | Avaliar desabilitar no workspace do treinamento |
| ⬜ | Confirmar se essa configuração também cobre a **importação de arquivos no Lakeflow Designer** | Databricks | Não confirmado na documentação consultada |
| ⬜ | **Conectores externos** restritos ou indisponíveis para o grupo do treinamento | Ailos (admin) | Controle por conector e por ferramenta |
| ⬜ | Compute **DBR 17.3+ ou serverless** para os labs de AI Functions | Ailos (plataforma) | Alinhado à descontinuação de 15/01/2027 |
| ⬜ | Notebook com erro proposital para o Lab 2 | Databricks | `notebooks/lab2_analise_admissoes_com_erros.py` · testar antes |
| ⬜ | Slide com as regras de uso seguro | Databricks + Ailos (governança) | Validar a redação com a Ailos (deck slide 2) |
| ⬜ | Genie Code e Lakeflow Designer habilitados para o grupo | Ailos (plataforma) | Testar com um usuário do grupo |
| ⬜ | Repositório Git para o Lab 5 | Ailos (plataforma) | Pasta Git do treinamento |
| ⬜ | Pasta `/Workspace/Shared/Treinamento-WS3` com permissão para o grupo | Ailos (plataforma) | Notebooks, dashboards, Designer, agents |
| ⬜ | Endpoint para o exemplo de `ai_query` | Databricks | Trocar o nome no notebook do Lab 4 |
| ⬜ | (Opcional) PDFs fictícios num volume governado para a demo de IA em documentos | Ailos (plataforma) | Só se a Ailos quiser a demo |
| ⬜ | Limpeza após a sessão | Ailos (plataforma) | Parte D do `02_acessos_e_sandbox.sql` + jobs, agendamentos, alertas |

## Pontos a confirmar com a Ailos

| Status | Ponto | Decisão |
|---|---|---|
| ⬜ | 1. Redação oficial das regras de uso seguro do ambiente (Abertura) | |
| ⬜ | 2. Se o upload de dados pela interface será desabilitado no workspace do treinamento | |
| ⬜ | 3. Política para conectores externos no Genie One e no Genie Code | |
| ⬜ | 4. Se querem a demonstração opcional de IA em documentos | |
| ⬜ | 5. Formato do hackathon: cenário fictício ou caso real com dados já anonimizados | |
| ⬜ | 6. Se os participantes poderão criar Metric Views e Genie Agents no schema de treinamento | |
| ⬜ | 7. Tempo de governança: 15 min (agenda) ou 20 min (detalhamento do PDF) | |
| ⬜ | 8. Data do hackathon e prêmios | |

## Campos a preencher nos materiais

- [ ] Nome do instrutor (deck slide 1)
- [ ] Redação oficial das regras (deck slide 2, notas)
- [ ] Data/formato do hackathon e link da pesquisa (deck slides 24 e 26)
- [ ] Repositório Git do Lab 5 (`designer/roteiro-lab5.md`)
- [ ] Endpoint do `ai_query` (notebook do Lab 4)
- [ ] Upload habilitado/desabilitado (`governanca/demo-governanca.md`)
