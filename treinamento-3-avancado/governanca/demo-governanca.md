# Governança de IA e integrações (demo + discussão)

Bloco **sem prática**. O objetivo é mostrar que essas funções existem, quem as controla e por que não devem ser usadas por conta própria.

> **Tempo:** a agenda do PDF reserva 15 min (3:45–4:00) para governança **e** fechamento, mas o detalhamento fala em 20 min. Sugestão: 10 min de governança + 5 min de fechamento, ou estender a sessão em 5 min. **[confirmar com a Ailos]**

## Roteiro (10 min)

| Tema | O que mostrar | Mensagem |
|---|---|---|
| **Conectores externos (MCP)** | Onde ficam os conectores no Genie One / Genie Code e que o admin controla quem usa cada conector e quais ferramentas ficam disponíveis | Na Ailos, a liberação passa pelo **processo oficial**. Não conecte por conta própria |
| **Upload de dados pela interface** | Que existe uma configuração de administrador que permite ou bloqueia o upload, inclusive de arquivos em Genie Agents | No workspace do treinamento: `[habilitado / desabilitado]`. Em produção, segue a política da Ailos |
| **Permissões sempre do usuário** | Uma pergunta no Genie One e o mesmo pedido no Genie Code: ambos só veem o que você vê | Isso **protege o dado**, mas **não impede** que alguém traga dado de fora. Daí as regras |
| **Unity AI Gateway** | Visão de governança e monitoramento centralizado do uso de modelos e agentes de IA | A plataforma tem como auditar e limitar o uso de IA |

**Se a Ailos não autorizar mostrar telas de admin:** usar só o slide 23 do deck e conduzir como discussão.

## Perguntas para a discussão

1. Um colega quer analisar uma planilha que recebeu por e-mail. O que ele deve fazer?
2. O Genie Code sugeriu ler um arquivo local. Você aceita?
3. Por que "o Genie só vê o que eu vejo" não é suficiente como controle?
4. Que integração externa faria sentido pedir pelo processo oficial?

## Demonstração opcional: IA em documentos (10 min, só se a Ailos quiser)

- Feita **só pelo instrutor**.
- **PDFs fictícios** carregados **previamente pelo time de plataforma** num local governado (volume do catálogo `treinamento`), nunca durante a turma.
- Mostrar, por exemplo, `ai_parse_document` + `ai_extract` sobre um regulamento fictício de produto.
- Deixar claro que **documentos reais só entram no Databricks pelo processo oficial de anonimização**.
- Itens a preparar: `[PDFs fictícios]` · `[volume governado]` · `[consulta de demo testada]`.
