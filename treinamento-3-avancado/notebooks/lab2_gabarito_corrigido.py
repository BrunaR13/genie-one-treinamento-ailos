# Databricks notebook source
# MAGIC %md
# MAGIC # Lab 2 · Gabarito (uso do instrutor)
# MAGIC
# MAGIC | # | Erro | Tipo | Correção |
# MAGIC |---|---|---|---|
# MAGIC | 1 | `data_admisao` (coluna com nome errado) | Quebra a execução (`UNRESOLVED_COLUMN`) | `data_admissao` |
# MAGIC | 2 | `isNotNull()` no filtro de ativos | **Silencioso**: conta os desligados (1.576) em vez dos ativos (10.424) | `isNull()` |
# MAGIC | 3 | `F.month()` agrupa meses de anos diferentes | **Silencioso**: jan/25 + jan/26 viram "1" | `F.date_trunc("month", ...)` |
# MAGIC
# MAGIC Mensagem: o Genie Code acha o erro 1 sozinho. Os erros 2 e 3 só aparecem se você **perguntar sobre a lógica** ou **conferir o número** com uma referência. É o mesmo checklist do analista do Treinamento 2.

# COMMAND ----------

from pyspark.sql import functions as F

SCHEMA = "treinamento.genie_one_ficticio"
cooperados = spark.table(f"{SCHEMA}.cooperados")
cooperativas = spark.table(f"{SCHEMA}.cooperativas")

base = (
    cooperados
    .join(cooperativas, on="id_cooperativa", how="inner")
    .select("id_cooperado", "nome_cooperativa", "tipo_pessoa", "data_admissao", "data_desligamento")
)

# COMMAND ----------

ativos = (
    base
    .filter(F.col("data_desligamento").isNull())
    .groupBy("nome_cooperativa")
    .agg(F.count("*").alias("cooperados_ativos"))
    .orderBy(F.desc("cooperados_ativos"))
)
display(ativos)  # total 10.424

# COMMAND ----------

admissoes_mes = (
    base
    .filter(F.col("data_admissao") >= "2025-01-01")
    .withColumn("mes", F.date_trunc("month", "data_admissao"))
    .groupBy("mes", "nome_cooperativa")
    .agg(F.count("*").alias("admissoes"))
    .orderBy("mes", "nome_cooperativa")
)
display(admissoes_mes)  # 2026: 1.653 admissões

# COMMAND ----------

# MAGIC %md ### Equivalente em SQL (exercício "converter")

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT c.nome_cooperativa, COUNT(*) AS cooperados_ativos
# MAGIC FROM treinamento.genie_one_ficticio.cooperados p
# MAGIC JOIN treinamento.genie_one_ficticio.cooperativas c USING (id_cooperativa)
# MAGIC WHERE p.data_desligamento IS NULL
# MAGIC GROUP BY ALL
# MAGIC ORDER BY cooperados_ativos DESC
