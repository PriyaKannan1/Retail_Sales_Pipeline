
from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("Retail Sales Ingestion") \
    .getOrCreate()

try:
    source_path = "gs://retail-sales-raw-517923/raw_retail_sales.csv"

    target_table = "banking-data-pipeline-517923.retail_raw.raw_retail_sales"

    # Read raw CSV data from Google Cloud Storage
    df = spark.read \
        .option("header", True) \
        .option("inferSchema", True) \
        .csv(source_path)

    # Display schema and record count
    df.printSchema()
    print("Total source records:", df.count())

    # Rename column for BigQuery compatibility
    df = df.withColumnRenamed("Customer ID", "CustomerID")

    # Load raw data into BigQuery
    df.write \
        .format("bigquery") \
        .option("table", target_table) \
        .option("writeMethod", "direct") \
        .mode("overwrite") \
        .save()

    print("Data successfully loaded into BigQuery.")
    print("Target table:", target_table)

finally:
    spark.stop()
