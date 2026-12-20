import pandas as pd

# Read the extracted raw dataset
file_path = "Data/raw_retail_sales.csv"

df = pd.read_csv(
    file_path,
    dtype={"Invoice": "string", "StockCode": "string"},
    parse_dates=["InvoiceDate"]
)

# Display dataset information
print("--- DATA TRANSFORMATION ---")

print("Total rows before transformation:", df.shape[0])
print("Total columns before transformation:", df.shape[1])

print("\nRaw dataset loaded successfully!")

# Investigate duplicate records
print("\n--- DUPLICATE INVESTIGATION ---")

duplicate_count = df.duplicated().sum()

print("Total duplicate records:", duplicate_count)

# Identify all records involved in duplication
duplicates = df[df.duplicated(keep=False)]

# Display sample duplicate records
print("\nSample duplicate records:")
print(duplicates.head(10).to_string(index=False))

print("\nDuplicate investigation completed!")


# Remove exact duplicate records
print("\n--- DUPLICATE REMOVAL ---")

rows_before = len(df)

df = df.drop_duplicates(keep="first")

rows_after = len(df)

print("Rows before removal:", rows_before)
print("Rows after removal:", rows_after)
print("Duplicates removed:", rows_before - rows_after)

# Validate duplicate removal
print("Remaining duplicates:", df.duplicated().sum())

print("\nDuplicate removal completed!")


# Investigate missing values
print("\n--- MISSING VALUE INVESTIGATION ---")

print("\nMissing values after duplicate removal:")
print(df.isnull().sum())

# Investigate missing Customer IDs
print("\n--- MISSING CUSTOMER ID INVESTIGATION ---")

missing_customers = df[df["Customer ID"].isnull()]

print("Total records with missing Customer ID:")
print(len(missing_customers))

print("\nSample records with missing Customer ID:")
print(missing_customers.head(10).to_string(index=False))

# Investigate potential sales with missing Customer IDs
print("\n--- MISSING CUSTOMER ID REVENUE IMPACT ---")

potential_sales = missing_customers[
    (missing_customers["Quantity"] > 0) &
    (missing_customers["Price"] > 0)
]

print("Potential sales records:", len(potential_sales))

missing_customer_revenue = (
    potential_sales["Quantity"] *
    potential_sales["Price"]
).sum()

print("Potential sales revenue:",
      round(missing_customer_revenue, 2))

# Handle missing Customer IDs
print("\n--- CUSTOMER ID HANDLING ---")

# Create customer identification status
df["CustomerStatus"] = df["Customer ID"].notna().map({
    True: "Identified",
    False: "Unknown"
})

# Validate customer status
print("\nCustomer status distribution:")
print(df["CustomerStatus"].value_counts())

print("\nTotal records after Customer ID handling:")
print(len(df))

print("\nCustomer ID handling completed!")

# Investigate missing product descriptions
print("\n--- MISSING DESCRIPTION INVESTIGATION ---")

missing_descriptions = df[df["Description"].isnull()]

print("Total missing descriptions:",
      len(missing_descriptions))

print("\nSample records with missing descriptions:")
print(missing_descriptions.head(10).to_string(index=False))

print("\nUnique StockCodes with missing descriptions:")
print(missing_descriptions["StockCode"].nunique())

# Investigate StockCode and Description mapping
print("\n--- PRODUCT DESCRIPTION MAPPING ---")

description_counts = (
    df.groupby("StockCode")["Description"].nunique()
)

print("StockCodes with one description:")
print((description_counts == 1).sum())

print("\nStockCodes with multiple descriptions:")
print((description_counts > 1).sum())

print("\nStockCodes with no available description:")
print((description_counts == 0).sum())

# Recover missing descriptions using unique StockCode mappings
print("\n--- MISSING DESCRIPTION RECOVERY ---")

missing_before = df["Description"].isnull().sum()

# Identify StockCodes with only one known description
unique_codes = description_counts[description_counts == 1].index

# Create a lookup mapping
description_lookup = (
    df[df["StockCode"].isin(unique_codes)]
    .dropna(subset=["Description"])
    .drop_duplicates(subset=["StockCode"])
    .set_index("StockCode")["Description"]
)

# Fill missing descriptions using StockCode
df["Description"] = df["Description"].fillna(
    df["StockCode"].map(description_lookup)
)

missing_after = df["Description"].isnull().sum()

print("Missing descriptions before:", missing_before)
print("Descriptions recovered:", missing_before - missing_after)
print("Remaining missing descriptions:", missing_after)

print("\nDescription recovery completed!")

# Handle remaining missing descriptions
print("\n--- REMAINING MISSING DESCRIPTION HANDLING ---")

# Replace unresolved descriptions with a placeholder
df["Description"] = df["Description"].fillna("Unknown Product")

# Validate missing description handling
print("Remaining missing descriptions:",
      df["Description"].isnull().sum())

print("Records with Unknown Product:",
      (df["Description"] == "Unknown Product").sum())

print("Total records after description handling:",
      len(df))

print("\nMissing description handling completed!")

# Investigate negative quantities
print("\n--- NEGATIVE QUANTITY INVESTIGATION ---")

negative_quantities = df[df["Quantity"] < 0]

print("Total records with negative quantities:",
      len(negative_quantities))

print("\nSample negative quantity records:")
print(negative_quantities.head(10).to_string(index=False))

# Investigate cancellation invoices
cancelled_invoices = negative_quantities[
    negative_quantities["Invoice"].astype(str)
    .str.startswith("C")
]

print("\nNegative quantity records with cancellation invoices:",
      len(cancelled_invoices))

print("Negative quantity records without cancellation invoices:",
      len(negative_quantities) - len(cancelled_invoices))

print("\nNegative quantity investigation completed!")

# Investigate non-cancellation negative quantities
print("\n--- NON-CANCELLATION INVESTIGATION ---")

non_cancelled_negative = negative_quantities[
    ~negative_quantities["Invoice"].astype(str)
    .str.startswith("C")
]

print("Total non-cancellation negative records:",
      len(non_cancelled_negative))

print("\nSample non-cancellation negative records:")
print(non_cancelled_negative.head(10).to_string(index=False))

# Investigate prices
print("\nRecords with zero price:",
      (non_cancelled_negative["Price"] == 0).sum())

print("Records with positive price:",
      (non_cancelled_negative["Price"] > 0).sum())

print("Records with negative price:",
      (non_cancelled_negative["Price"] < 0).sum())

print("\nMost common descriptions:")
print(non_cancelled_negative["Description"].value_counts().head(10))

print("\nNon-cancellation investigation completed!")

# Classify transaction types
print("\n--- TRANSACTION CLASSIFICATION ---")

is_cancelled = df["Invoice"].astype(str).str.startswith("C")

# Default classification
df["TransactionType"] = "Review Required"

# Identify sales
df.loc[
    (df["Quantity"] > 0) &
    (df["Price"] > 0) &
    (~is_cancelled),
    "TransactionType"
] = "Sale"

# Identify cancellations
df.loc[
    (df["Quantity"] < 0) &
    (df["Price"] > 0) &
    is_cancelled,
    "TransactionType"
] = "Cancellation"

# Identify potential inventory adjustments
df.loc[
    (df["Quantity"] < 0) &
    (df["Price"] == 0) &
    (~is_cancelled),
    "TransactionType"
] = "Inventory Adjustment"

# Validate transaction classification
print("\nTransaction type distribution:")
print(df["TransactionType"].value_counts())

print("\nTotal records after classification:", len(df))

print("\nTransaction classification completed!")

# Investigate zero and negative prices
print("\n--- PRICE INVESTIGATION ---")

zero_price = df[df["Price"] == 0]

negative_price = df[df["Price"] < 0]

print("Total zero price records:",
      len(zero_price))

print("Total negative price records:",
      len(negative_price))

print("\nSample zero price records:")
print(zero_price.head(10).to_string(index=False))

print("\nSample negative price records:")
print(negative_price.head(10).to_string(index=False))

print("\nZero price transaction types:")
print(zero_price["TransactionType"].value_counts())

print("\nNegative price transaction types:")
print(negative_price["TransactionType"].value_counts())

print("\nPrice investigation completed!")

# Investigate remaining transaction exceptions
print("\n--- EXCEPTION INVESTIGATION ---")

review_records = df[
    df["TransactionType"] == "Review Required"
]

print("Total records requiring review:",
      len(review_records))

# Investigate zero-price exceptions
print("\nZero-price exception descriptions:")

print(
    review_records[review_records["Price"] == 0]
    ["Description"].value_counts().head(15)
)

# Investigate negative-price exceptions
print("\nNegative-price exception records:")

print(
    review_records[review_records["Price"] < 0]
    .to_string(index=False)
)

# Investigate positive-price exceptions
print("\nPositive-price exception records:")

print(
    review_records[review_records["Price"] > 0]
    .to_string(index=False)
)

print("\nException investigation completed!")

# Classify remaining transaction exceptions
print("\n--- EXCEPTION CLASSIFICATION ---")

# Classify zero-value transactions
df.loc[
    (df["TransactionType"] == "Review Required") &
    (df["Price"] == 0),
    "TransactionType"
] = "Zero Value Transaction"

# Classify bad debt adjustments
df.loc[
    (df["TransactionType"] == "Review Required") &
    (df["Price"] < 0) &
    (df["Description"] == "Adjust bad debt"),
    "TransactionType"
] = "Accounting Adjustment"

# Classify manual adjustments
df.loc[
    (df["TransactionType"] == "Review Required") &
    (df["Price"] > 0) &
    (df["Description"] == "Manual") &
    is_cancelled,
    "TransactionType"
] = "Manual Adjustment"

# Validate final classification
print("\nFinal transaction type distribution:")
print(df["TransactionType"].value_counts())

print("\nRemaining records requiring review:",
      (df["TransactionType"] == "Review Required").sum())

print("\nTotal records after exception classification:",
      len(df))

print("\nException classification completed!")

# Create derived financial columns
print("\n--- REVENUE CALCULATION ---")

# Calculate original transaction amount
df["TransactionAmount"] = (
    df["Quantity"] * df["Price"]
).round(2)

# Calculate sales revenue
df["SalesRevenue"] = df["TransactionAmount"].where(
    df["TransactionType"] == "Sale", 0
)

# Calculate cancellation amount
df["CancellationAmount"] = df["TransactionAmount"].abs().where(
    df["TransactionType"] == "Cancellation", 0
)

# Calculate net revenue
df["NetRevenue"] = (
    df["SalesRevenue"] - df["CancellationAmount"]
).round(2)

# Display financial summary
print("\nTotal gross sales:",
      round(df["SalesRevenue"].sum(), 2))

print("Total cancellation amount:",
      round(df["CancellationAmount"].sum(), 2))

print("Total net revenue:",
      round(df["NetRevenue"].sum(), 2))

print("\nSample derived columns:")

print(df[
    ["Quantity", "Price", "TransactionType",
     "TransactionAmount", "SalesRevenue",
     "CancellationAmount", "NetRevenue"]
].head(10).to_string(index=False))

print("\nRevenue calculation completed!")

# Create date-based derived columns
print("\n--- DATE TRANSFORMATION ---")

# Convert InvoiceDate to datetime format
df["InvoiceDate"] = pd.to_datetime(
    df["InvoiceDate"]
)

# Extract date components
df["InvoiceYear"] = df["InvoiceDate"].dt.year
df["InvoiceMonth"] = df["InvoiceDate"].dt.month
df["MonthName"] = df["InvoiceDate"].dt.month_name()
df["InvoiceQuarter"] = df["InvoiceDate"].dt.quarter
df["InvoiceDay"] = df["InvoiceDate"].dt.day
df["DayName"] = df["InvoiceDate"].dt.day_name()
df["InvoiceHour"] = df["InvoiceDate"].dt.hour

df["YearMonth"] = (
    df["InvoiceDate"].dt.strftime("%Y-%m")
)

# Validate derived date columns
print("\nSample date transformations:")

print(df[
    ["InvoiceDate", "InvoiceYear",
     "InvoiceMonth", "MonthName",
     "InvoiceQuarter", "InvoiceDay",
     "DayName", "InvoiceHour", "YearMonth"]
].head(10).to_string(index=False))

print("\nEarliest invoice date:",
      df["InvoiceDate"].min())

print("Latest invoice date:",
      df["InvoiceDate"].max())

print("\nDate transformation completed!")