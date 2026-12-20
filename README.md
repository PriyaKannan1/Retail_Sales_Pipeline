
# Retail Sales Intelligence – End-to-End Data Engineering Pipeline

## 1. Project Overview

This project demonstrates an end-to-end cloud-based data engineering and analytics solution for retail sales data.

The pipeline processes historical retail transactions from December 2009 to December 2011, transforming raw transactional data into reliable, analytics-ready datasets and an interactive business intelligence dashboard.

The solution integrates Python, PySpark, Google Cloud Storage, Google Cloud Dataproc, BigQuery, dbt, SQL, and Power BI.

## 2. Business Objectives

- Build a scalable cloud-based data pipeline.
- Extract and ingest historical retail transaction data.
- Identify and handle data quality issues.
- Transform raw data into structured analytical models.
- Classify sales, returns, cancellations, and invalid transactions.
- Develop daily, country-level, and product-level sales aggregations.
- Implement automated data quality tests.
- Validate data accuracy through SQL reconciliation.
- Deliver an interactive dashboard for business decision-making.

## 3. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data extraction and preprocessing |
| Pandas | Excel and CSV data processing |
| PySpark | Distributed data processing |
| Google Cloud Storage | Raw data storage |
| Google Cloud Dataproc | Serverless Spark processing |
| Google BigQuery | Cloud data warehouse |
| dbt | Data transformation, modeling, testing and documentation |
| SQL | Data analysis and reconciliation |
| Power BI | Business intelligence and visualization |
| DAX | Business KPI calculations |
| Visual Studio Code | Development environment |

## 4. End-to-End Architecture

```mermaid
flowchart TD
    A["Online Retail II Excel Dataset"] --> B["Python / Pandas Data Extraction"]
    B --> C["Raw CSV File"]
    C --> D["Google Cloud Storage"]
    D --> E["Dataproc Serverless / PySpark"]
    E --> F["BigQuery - Raw Data Layer"]
    F --> G["dbt - Staging Layer"]
    G --> H["dbt - Fact Table"]
    H --> I["Daily Sales Aggregation"]
    H --> J["Country Sales Aggregation"]
    H --> K["Product Sales Aggregation"]
    H --> L["Power BI - Executive Dashboard"]
    G -.-> M["Automated Data Quality Tests"]
    H -.-> M
    I -.-> M
    J -.-> M
    K -.-> M
    M --> N["Data Reconciliation and Validation"]
```

## 5. Dataset

**Source:** Online Retail II Dataset — UCI Machine Learning Repository

**Dataset URL:** https://archive.ics.uci.edu/dataset/502/online+retail+ii

**Dataset Citation:** Chen, D. (2012). Online Retail II [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5CG6D

**License:** [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/)

The original dataset was converted into CSV format, processed, transformed, and aggregated for this data engineering and analytics project.

### Dataset Download and Reproduction

The original Excel dataset and generated CSV file are excluded from GitHub to keep the repository lightweight.

To reproduce the data extraction process:

1. Download the Online Retail II dataset from the source URL above.
2. Create a `Data` folder in the project root directory.
3. Save the downloaded Excel file as `Data/online_retail_II.xlsx`.
4. Install the required Python dependencies from `requirements.txt`.
5. Run `python extract_data.py` to generate the raw CSV file.

The generated CSV file is used as input for the subsequent cloud ingestion and data processing stages.


Data includes:

- Invoice identifiers
- Product identifiers
- Product descriptions
- Transaction quantities
- Invoice dates
- Unit prices
- Customer identifiers
- Countries

Dataset statistics:

- Raw transaction records: 1,067,371
- Valid sales transaction lines: 1,041,670
- Reporting period: December 1, 2009 to December 9, 2011
- Raw CSV file size: approximately 95.9 MB

## 6. Data Extraction and Ingestion

Python scripts were developed to extract and prepare the retail transaction dataset.

The source Excel dataset was converted into CSV format and uploaded to Google Cloud Storage.

Cloud Storage bucket:

retail-sales-raw-517923

Files:

- raw_retail_sales.csv
- retail_sales_ingestion.py
- retail_sales_bigquery_load.py

PySpark was used through Google Cloud Dataproc Serverless to read the source data, inspect the schema, validate ingestion, and load the data into BigQuery.

Successfully executed Dataproc jobs:

- retail-sales-ingestion
- retail-sales-bigquery-load

## 7. BigQuery Data Warehouse

The warehouse is organized into two primary datasets.

### Raw Layer: retail_raw

- raw_retail_sales

The raw layer stores the ingested transactional data and provides the source for downstream transformations.

### Analytics Layer: retail_analytics

- stg_retail_sales
- fct_retail_sales
- agg_daily_sales
- agg_country_sales
- agg_product_sales

The analytics layer provides structured datasets for reporting, validation, and business intelligence.

## 8. dbt Data Transformation and Modeling

### Staging Model

stg_retail_sales

Responsibilities:

- Standardize column names.
- Convert fields into appropriate data types.
- Prepare transaction dates.
- Calculate transaction amounts.
- Prepare data for downstream analytical processing.

### Fact Model

fct_retail_sales

Responsibilities:

- Maintain transaction-level analytical records.
- Classify transaction types.
- Distinguish valid sales from returns, cancellations, and invalid transactions.
- Support customer and sales analysis.

### Aggregation Models

agg_daily_sales:

- Daily sales performance.
- Daily transaction volumes.
- Daily units sold.

agg_country_sales:

- Country-level sales performance.
- Geographic sales distribution.
- Country-level transaction volumes.

agg_product_sales:

- Product-level sales performance.
- Product sales rankings.
- Product-level transaction volumes.

## 9. Data Quality and Automated Testing

Data quality checks were implemented using dbt generic and singular tests.

Generic tests include:

- Not-null validation.
- Uniqueness validation.
- Accepted-value validation where configured.

Custom singular tests:

- assert_total_amount.sql
- assert_transaction_classification.sql
- assert_sales_reconciliation.sql

These tests validate transaction amount calculations, transaction classification logic, and reconciliation between fact and aggregation models.

### Test Execution Results

| Metric | Result |
|---|---:|
| Generic tests | 19 |
| Custom singular tests | 3 |
| Total tests | 22 |
| Passed | 22 |
| Warnings | 0 |
| Errors | 0 |
| Skipped | 0 |

All 22 dbt data tests passed successfully.

## 10. Data Reconciliation and Validation

SQL validation queries were developed in BigQuery to verify data accuracy and consistency across the pipeline.

Validation activities include:

- Source-to-target row count reconciliation.
- Data quality assessment.
- Detailed data profiling.
- Transaction amount validation.
- Return and cancellation classification.
- Customer status validation.
- Daily sales aggregation reconciliation.
- Country sales aggregation reconciliation.
- Product sales aggregation reconciliation.
- Power BI KPI reconciliation.
- Filtered dashboard KPI validation.

### Aggregation Reconciliation Results

| Data Layer | Transaction Lines | Units Sold | Total Sales (GBP) |
|---|---:|---:|---:|
| Fact Table | 1,041,670 | 11,420,305 | 20,972,594.568 |
| Daily Aggregation | 1,041,670 | 11,420,305 | 20,972,594.568 |
| Country Aggregation | 1,041,670 | 11,420,305 | 20,972,594.568 |
| Product Aggregation | 1,041,670 | 11,420,305 | 20,972,594.568 |

All three aggregation models reconciled successfully against the valid sales records in the fact table.

## 11. Data Lineage and Documentation

dbt documentation was generated to visualize dependencies between source tables, staging models, fact models, aggregation models, and custom tests.

Commands:

    dbt docs generate
    dbt docs serve

The lineage graph provides visibility into model dependencies and supports troubleshooting, maintainability, and impact analysis.

## 12. Power BI Dashboard

Dashboard: Retail Sales Intelligence Dashboard

Page: Executive Overview

Power BI was connected to BigQuery using DirectQuery.

Dashboard features:

- Six business KPI cards.
- Daily sales trend visualization.
- Top 10 countries by sales.
- Top 10 products by sales.
- Interactive date range slicer.
- Interactive country slicer.
- Cross-visual interactions.

### Business KPIs

| KPI | Validated Result |
|---|---:|
| Total Sales | GBP 20,972,594.57 |
| Total Units Sold | 11,420,305 |
| Total Transaction Lines | 1,041,670 |
| Total Orders | 40,077 |
| Unique Customers | 5,878 |
| Average Order Value | GBP 523.31 |

All six dashboard KPIs matched the corresponding BigQuery SQL validation results at the displayed precision.

### Filtered KPI Validation

Country: Germany

Date Range: January 1, 2011 to December 9, 2011

| KPI | Validated Result |
|---|---:|
| Total Sales | GBP 213,626.00 |
| Total Units Sold | 112,384 |
| Total Transaction Lines | 8,528 |
| Total Orders | 427 |
| Unique Customers | 93 |
| Average Order Value | GBP 500.30 |

The filtered dashboard results matched the corresponding BigQuery validation query at the displayed precision.

## 13. Key Business Insights

- The United Kingdom is the largest contributing market by sales.
- Sales activity demonstrates noticeable peaks during certain periods of the year.
- Revenue is concentrated among several high-performing product categories and transaction descriptions.
- Country-level analysis enables comparison of geographic sales performance.
- Interactive filtering allows business users to investigate specific markets and reporting periods.

## 14. Project Structure

    Retail_Sales_Pipeline/
    |
    |-- Data/
    |   |-- online_retail_II.xlsx
    |   |-- raw_retail_sales.csv
    |
    |-- extract_data.py
    |-- transform_data.py
    |-- retail_sales_ingestion.py
    |-- retail_sales_bigquery_load.py
    |
    |-- retail_sales_dbt/
    |   |-- models/
    |   |   |-- staging/
    |   |   |-- marts/
    |   |-- tests/
    |   |-- dbt_project.yml
    |
    |-- Screenshots/
    |-- logs/
    |-- README.md

Power BI report: Retail_Sales_Intelligence.pbix

## 15. Pipeline Execution

Prerequisites:

- Python environment with required dependencies.
- Google Cloud project and appropriate permissions.
- Cloud Storage bucket.
- Dataproc Serverless access.
- BigQuery datasets.
- Configured dbt BigQuery profile.
- Power BI Desktop.

Execution sequence:

1. Extract the source Excel dataset using Python.
2. Prepare the raw CSV file.
3. Upload the source data and Spark scripts to Cloud Storage.
4. Execute the Dataproc Serverless ingestion job.
5. Execute the Dataproc BigQuery loading job.
6. Run dbt transformations.
7. Execute automated dbt tests.
8. Perform BigQuery SQL reconciliation.
9. Generate dbt documentation.
10. Connect Power BI to BigQuery and validate dashboard results.

From the retail_sales_dbt directory:

    dbt debug
    dbt run
    dbt test
    dbt docs generate
    dbt docs serve

## 16. Limitations and Future Enhancements

The current implementation demonstrates a historical batch-processing pipeline.

Potential future enhancements include:

- Automated pipeline orchestration using Apache Airflow or Cloud Composer.
- Scheduled and incremental data ingestion.
- Incremental dbt models.
- Automated failure notifications.
- CI/CD integration.
- Centralized monitoring and alerting.
- BigQuery partitioning and clustering optimization.
- Advanced customer segmentation.
- Sales forecasting and machine learning integration.
- Enhanced reporting for returns and net revenue.

The current sales KPIs represent transactions classified as valid sales rather than net revenue after returns.

## 17. Conclusion

This project demonstrates the implementation of an end-to-end cloud data engineering and business intelligence solution, covering data extraction, distributed processing, cloud storage, data warehousing, SQL transformations, automated testing, data reconciliation, lineage documentation, and interactive reporting.

The solution processed more than one million raw transaction records, successfully passed 22 automated data quality tests, reconciled analytical aggregations, and delivered validated business KPIs through Power BI.

## Power BI Report Access

The `Retail_Sales_Intelligence.pbix` file contains the interactive retail sales dashboard developed using Power BI Desktop.

The report connects to Google BigQuery using DirectQuery mode. Accessing live data requires appropriate Google Cloud authentication and permissions to the underlying BigQuery datasets.

For reviewers without Google Cloud access, dashboard screenshots and SQL reconciliation results are provided in the `Screenshots` folder to demonstrate the reporting functionality and validated business metrics.

No authentication credentials are included in the project submission.

## Author

Priyadharshini Kannan

Retail Sales Intelligence – Data Engineering and Analytics Project
