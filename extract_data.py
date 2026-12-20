import pandas as pd

# Define the source file
file_path = "Data/online_retail_II.xlsx"

# Extract data from Excel
df = pd.read_excel(file_path, sheet_name=0)

# Display the first five records
print(df.head())

# Display total rows and columns
print("Total rows:", df.shape[0])
print("Total columns:", df.shape[1])

print("Data extraction successful!")

# Data profiling
print("\n--- DATA PROFILING ---")

# Display column names
print("\nColumn names:")
print(df.columns.tolist())

# Check data types
print("\nData types:")
print(df.dtypes)

# Check missing values
print("\nMissing values:")
print(df.isnull().sum())

# Check duplicate records
print("\nDuplicate records:")
print(df.duplicated().sum())

# Check negative quantities
print("\nNegative quantities:")
print((df["Quantity"] < 0).sum())

# Check zero or negative prices
print("\nZero or negative prices:")
print((df["Price"] <= 0).sum())

print("\nData profiling completed!")


# Identify all worksheets in the source file
excel_file = pd.ExcelFile(file_path)

print("\nAvailable worksheets:")
print(excel_file.sheet_names)

# Extract data from both worksheets
df1 = df
df2 = pd.read_excel(excel_file, sheet_name="Year 2010-2011")

# Display individual worksheet counts
print("\nFirst worksheet records:", len(df1))
print("Second worksheet records:", len(df2))

# Combine both worksheets
df_combined = pd.concat([df1, df2], ignore_index=True)

# Display combined dataset information
print("\n--- COMBINED DATASET ---")
print("Total rows:", df_combined.shape[0])
print("Total columns:", df_combined.shape[1])

print("\nData combination successful!")

# Profile the complete dataset
print("\n--- COMPLETE DATA PROFILING ---")

# Check column names
print("\nColumn names:")
print(df_combined.columns.tolist())

# Check data types
print("\nData types:")
print(df_combined.dtypes)

# Check missing values
print("\nMissing values:")
print(df_combined.isnull().sum())

# Check duplicate records
print("\nDuplicate records:")
print(df_combined.duplicated().sum())

# Check negative quantities
print("\nNegative quantities:")
print((df_combined["Quantity"] < 0).sum())

# Check zero or negative prices
print("\nZero or negative prices:")
print((df_combined["Price"] <= 0).sum())

# Check transaction date range
print("\nEarliest transaction:")
print(df_combined["InvoiceDate"].min())

print("\nLatest transaction:")
print(df_combined["InvoiceDate"].max())

print("\nComplete data profiling successful!")

# Save the combined raw dataset
df_combined.to_csv(
    "Data/raw_retail_sales.csv",
    index=False
)

print("\nRaw dataset saved successfully!")