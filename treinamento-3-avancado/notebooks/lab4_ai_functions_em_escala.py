# Databricks notebook source
# MAGIC %md
# MAGIC # Lab 4 · AI Functions em escala
# MAGIC
# MAGIC Classificar e extrair informações de textos fictícios de atendimento **em SQL e em PySpark**, medindo **qualidade** e **custo**.
# MAGIC
# MAGIC - Compute: **serverless** ou **DBR 17.3+**. As AI Functions deixam de funcionar em runtimes anteriores ao 17.3 a partir de **15/01/2027**.
# MAGIC - Grave resultados só no sandbox: `treinamento.ws3_sandbox.<tabela>_<iniciais>`.
# MAGIC
# MAGIC ⚠️ Regras do ambiente: só dados fictícios; sem upload de arquivos; sem conectores externos.

# COMMAND ----------

dbutils.widgets.text("iniciais", "xyz", "Suas iniciais")
INICIAIS = dbutils.widgets.get("iniciais").strip().lower()
SCHEMA = "treinamento.genie_one_ficticio"
SANDBOX = "treinamento.ws3_sandbox"
LABELS = '["Cartão","Crédito","Conta corrente","PIX","Atendimento"]'

# COMMAND ----------

# MAGIC %md ## 1. Revisão rápida em SQL (amostra com LIMIT)

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT id_atendimento, texto_atendimento,
# MAGIC        ai_classify(texto_atendimento, '["Cartão","Crédito","Conta corrente","PIX","Atendimento"]',
# MAGIC                    map('version','2.0')):response[0]::STRING                 AS motivo_ia,
# MAGIC        ai_extract(texto_atendimento, '{"produto":{"type":"string"},"valor":{"type":"number"}}',
# MAGIC                   map('version','2.0')):response:valor::DOUBLE              AS valor_ia,
# MAGIC        ai_summarize(texto_atendimento, 12)                                   AS resumo
# MAGIC FROM treinamento.genie_one_ficticio.atendimentos
# MAGIC LIMIT 5

# COMMAND ----------

# MAGIC %md ## 2. O mesmo em PySpark

# COMMAND ----------

from pyspark.sql import functions as F

atend = spark.table(f"{SCHEMA}.atendimentos")
amostra = atend.limit(20)  # SEMPRE comece com amostra

classificado = amostra.withColumn(
    "motivo_ia",
    F.expr(f"ai_classify(texto_atendimento, '{LABELS}', map('version','2.0')):response[0]::STRING"),
)
display(classificado.select("id_atendimento", "motivo_registrado", "motivo_ia", "texto_atendimento"))

# COMMAND ----------

# MAGIC %md ## 3. Medir a qualidade numa amostra rotulada
# MAGIC `atendimentos_rotulados` tem 60 atendimentos com o **motivo correto**. Compare a IA e o atendente com o rótulo.

# COMMAND ----------

rotulados = spark.table(f"{SCHEMA}.atendimentos_rotulados")
avaliacao = (
    atend.join(rotulados, "id_atendimento")
    .withColumn("motivo_ia", F.expr(f"ai_classify(texto_atendimento, '{LABELS}', map('version','2.0')):response[0]::STRING"))
    .cache()
)
display(
    avaliacao.agg(
        F.count("*").alias("linhas"),
        F.avg((F.col("motivo_ia") == F.col("motivo_correto")).cast("int")).alias("acuracia_ia"),
        F.avg((F.col("motivo_registrado") == F.col("motivo_correto")).cast("int")).alias("acuracia_atendente"),
    )
)
# Referência: o atendente acerta 53/60 (88,3%). A IA deveria ficar acima disso; confira os erros:
display(avaliacao.filter("motivo_ia <> motivo_correto").select("texto_atendimento", "motivo_correto", "motivo_ia"))

# COMMAND ----------

# MAGIC %md ## 4. Processar só o necessário e gravar uma vez
# MAGIC Só os atendimentos que o atendente marcou como **"Outros"** precisam de reclassificação (42 de 400).

# COMMAND ----------

reclass = (
    atend.filter("motivo_registrado = 'Outros'")
    .withColumn("motivo_ia", F.expr(f"ai_classify(texto_atendimento, '{LABELS}', map('version','2.0')):response[0]::STRING"))
)
destino = f"{SANDBOX}.atendimentos_reclassificados_{INICIAIS}"
reclass.write.mode("overwrite").saveAsTable(destino)
display(spark.table(destino).groupBy("motivo_ia").count())

# COMMAND ----------

# MAGIC %md ## 5. `ai_query` (quando nenhuma função pronta serve)
# MAGIC Exemplo: sugerir a **próxima ação** do atendimento em saída estruturada. Troque o endpoint por um disponível no workspace.

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT id_atendimento, texto_atendimento,
# MAGIC        ai_query(
# MAGIC          'databricks-meta-llama-3-3-70b-instruct',   -- [endpoint disponível no workspace]
# MAGIC          concat('Você é um atendente de cooperativa. Em até 15 palavras, sugira a próxima ação para: ', texto_atendimento),
# MAGIC          failOnError => false
# MAGIC        ).response AS proxima_acao
# MAGIC FROM treinamento.genie_one_ficticio.atendimentos
# MAGIC LIMIT 5

# COMMAND ----------

# MAGIC %md
# MAGIC ## 6. Custo: boas práticas
# MAGIC - Teste com **LIMIT** antes de rodar na tabela inteira.
# MAGIC - Meça a qualidade numa **amostra rotulada** antes de escalar.
# MAGIC - Processe **só o necessário** (como o filtro "Outros" acima) e **grave o resultado uma vez**; não chame IA em toda consulta.
# MAGIC - Acompanhe o consumo (o time de plataforma pode mostrar o uso em system tables).
# MAGIC - Revise os workloads com `ai_classify` em runtime anterior ao **DBR 17.3** antes de **15/01/2027**.
