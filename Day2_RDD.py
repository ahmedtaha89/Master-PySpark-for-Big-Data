from pyspark.sql import SparkSession

spark = SparkSession.builder.getOrCreate()

sc = spark.sparkContext

spark

import numpy as np

data = np.arange(1,51)

print(data)


rdd1 = sc.parallelize(data)

rdd2 = rdd1.map(lambda x : x**2)
rdd3 = rdd2.map(lambda x : x+20)
rdd4 = rdd2.map(lambda x : x-20)
rdd5 = rdd2.map(lambda x : x*20)
rdd6 = rdd2.map(lambda x : x/20)

rdd2.cache()

print("\n")

print(rdd2.collect())

print("\n")

print(rdd2.take(5))

rdd_file = sc.textFile("example.txt")
print(rdd_file.collect())

rdd_file2 = rdd_file.filter(lambda line : 'second' in line)

print(rdd_file2.collect())


