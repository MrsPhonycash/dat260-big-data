"""
DAT 260 Labs: Diving deeper with Spark

Reading a CSV file into a Spark DataFrame, building a DataFrame from a Row
schema, exploring and transforming columns, and parsing text.

In the lab, I entered these commands one line at a time in the PySpark shell.
"""

from pyspark.sql import Row, SparkSession
from pyspark.sql import functions as F

# SQLContext is deprecated as of Spark 3.0, so this uses SparkSession instead
spark = SparkSession.builder.appName("DAT260").getOrCreate()


# --- Reading a CSV file into a Spark DataFrame ---
df = spark.read.csv("data/iris.csv", header=True, inferSchema=True)
print(type(df))
df.show(4)


# --- Exploring the DataFrame ---
df.printSchema()
df.select("sepal_length", "species").show(5)
df.filter(df.petal_length > 5).show(5)
df.groupBy("species").agg(F.avg("sepal_width").alias("avg_sepal_width")).show()


# --- Adding, renaming, and removing columns ---
df = df.withColumn("half_sepal_width", df.sepal_width / 2.0)
df = df.withColumnRenamed("sepal_width", "Iris")
df = df.drop("sepal_length")
df.show(4)


# --- Creating a DataFrame from a Row schema ---
na_schema = Row("Name", "Age")
na_list = [na_schema("Ankit", 23), na_schema("Tyler", 26), na_schema("Preity", 36)]
df_na = spark.createDataFrame(na_list)
print(type(df_na))
df_na.show()


# --- Parsing text: split lines into words and count them ---
lines = spark.sparkContext.textFile("data/sample.txt")
words = (lines.flatMap(lambda line: line.lower().split())
              .filter(lambda word: word.isalpha()))
counts = words.map(lambda word: (word, 1)).reduceByKey(lambda a, b: a + b)
print(counts.takeOrdered(10, key=lambda pair: -pair[1]))

spark.stop()
