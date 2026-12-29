# Instruções do Genie Code: exemplo para a Ailos

Texto para colar nas **instruções do Genie Code** (pessoais ou do workspace, conforme a política). É um **ponto de partida**: o time de plataforma deve revisar e oficializar as convenções reais.

```text
CONTEXTO
- Trabalho com dados de cooperativas de crédito da Ailos. Escreva comentários e nomes de variáveis em português.
- No treinamento, use só o catálogo `treinamento`: leia de `genie_one_ficticio` e crie em `ws3_sandbox`
  com o sufixo das minhas iniciais (ex.: base_cooperados_brr).

REGRAS DE DADOS (obrigatórias)
- Nunca sugira upload de arquivos, leitura de arquivos locais ou conexão com fontes externas.
- Nunca grave dados fora do schema de sandbox.
- Se uma análise pedir dados que não estão no Unity Catalog, diga isso e pare.

CÓDIGO
- PySpark: use `from pyspark.sql import functions as F` e a API de DataFrame; evite pandas em tabelas grandes.
- SQL: palavras-chave em maiúsculas, CTEs nomeadas, `GROUP BY ALL` para agregações simples.
- Datas: `DATE'AAAA-MM-DD'` em SQL; `F.date_trunc("month", ...)` para meses (nunca `F.month` sozinho).
- Tabelas sempre com nome completo (catalogo.schema.tabela).
- Antes de gravar, mostre a contagem de linhas e uma amostra.

DEFINIÇÕES DE NEGÓCIO
- Cooperado ativo: data_desligamento IS NULL (ou não desligado até a data de referência).
- Inadimplente: algum contrato com dias_atraso > 90 no fechamento considerado; % sobre tomadores.
- Crédito é foto mensal: filtre sempre data_referencia (último fechamento = MAX(data_referencia)).
- Cartão ativo: situacao_cartao = 'Ativo'.

AI FUNCTIONS
- Sempre teste com LIMIT antes de rodar em muitas linhas e grave o resultado uma vez.
- Use compute serverless ou DBR 17.3+.

NOMES
- Tabelas: snake_case, prefixo por camada quando houver (bronze_, silver_, gold_), sem acentos.
- Notebooks: <assunto>_<objetivo>, ex.: carteira_inadimplencia_mensal.
```
