from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("PyCharmSparkTest") \
    .master("local[*]") \
    .getOrCreate()

data = [("Ram", 34), ("Sita", 29), ("Laxman", 31)]
columns = ["FirstName", "Age"]

df = spark.createDataFrame(data, columns)
df.show()

spark.stop()