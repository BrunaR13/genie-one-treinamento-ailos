# Databricks notebook source
# MAGIC %md
# MAGIC # Lab 2 · Parte B · Notebook com erros propositais
# MAGIC
# MAGIC Este notebook calcula **admissões e cooperados ativos por cooperativa e por mês** sobre os dados fictícios.
# MAGIC Ele tem **3 erros de propósito**: um que quebra a execução e dois que geram números errados sem dar erro.
# MAGIC
# MAGIC **Sua tarefa:** use o **Genie Code** para encontrar e corrigir os três.
# MAGIC 1. Rode tudo. Quando der erro, peça ao Genie Code: *"diagnostique e corrija este erro"*.
# MAGIC 2. Com o notebook rodando, pergunte: *"o número de cooperados ativos faz sentido? Revise a lógica deste notebook."*
# MAGIC 3. Confira cada sugestão antes de aceitar (aprovação manual).
# MAGIC
# MAGIC > Valores de referência: **10.424** cooperados ativos hoje · **1.653** admissões em 2026.
# MAGIC
# MAGIC ⚠️ Regras do ambiente: só dados fictícios; sem upload de arquivos; sem conectores externos.

# COMMAND ----------

from pyspark.sql import functions as F

SCHEMA = "treinamento.genie_one_ficticio"

cooperados = spark.table(f"{SCHEMA}.cooperados")
cooperativas = spark.table(f"{SCHEMA}.cooperativas")

# COMMAND ----------

# MAGIC %md ### 1. Base com o nome da cooperativa

# COMMAND ----------

base = (
    cooperados
    .join(cooperativas, on="id_cooperativa", how="inner")
    .select("id_cooperado", "nome_cooperativa", "tipo_pessoa", "data_admisao", "data_desligamento")
)
display(base.limit(5))

# COMMAND ----------

# MAGIC %md ### 2. Cooperados ativos hoje, por cooperativa

# COMMAND ----------

ativos = (
    base
    .filter(F.col("data_desligamento").isNotNull())
    .groupBy("nome_cooperativa")
    .agg(F.count("*").alias("cooperados_ativos"))
    .orderBy(F.desc("cooperados_ativos"))
)
display(ativos)
print("Total de ativos:", ativos.agg(F.sum("cooperados_ativos")).first()[0])

# COMMAND ----------

# MAGIC %md ### 3. Admissões por mês (últimos 2 anos)

# COMMAND ----------

admissoes_mes = (
    base
    .filter(F.col("data_admissao") >= "2025-01-01")
    .withColumn("mes", F.month("data_admissao"))
    .groupBy("mes", "nome_cooperativa")
    .agg(F.count("*").alias("admissoes"))
    .orderBy("mes", "nome_cooperativa")
)
display(admissoes_mes)

# COMMAND ----------

# MAGIC %md ### 4. Peça ao Genie Code
# MAGIC - *"Crie um gráfico de linha com as admissões mensais de 2025 e 2026 por cooperativa e interprete o resultado em 3 frases."*
# MAGIC - *"Converta a célula 2 para SQL."*
