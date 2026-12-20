from pyspark.sql import SparkSession

spark = SparkSession.builder.appName('Retail Sales Ingestion').getOrCreate()
try:
    source_path = 'gs://retail-sales-raw-517923/raw_retail_sales.csv'
    df = spark.read.option('header', True).option('inferSchema', True).csv(source_path)
    df.printSchema()
    print('Total records:', df.count())
    print('Raw data ingestion test completed successfully.')
finally:
    spark.stop()
