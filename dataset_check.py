import pandas as pd
# Load dataset
df = pd.read_csv("../Dataset/HR_Analytics_Final.csv")

# Display first 5 rows
print(df.head())

# Dataset shape
print("Dataset Shape:", df.shape)

# Column names
print("Columns:", df.columns.tolist())

# Dataset information
print(df.info())

# Missing values
print(df.isnull().sum())

# Duplicate records
print("Duplicates:", df.duplicated().sum())
# =================================
# ADDITIONAL DATA QUALITY CHECKS
# =================================

# 1. Check unique values
print("\n--- UNIQUE VALUES ---")

for column in df.columns:
    print(column, ":", df[column].nunique())


# 2. Check Attrition distribution
print("\n--- ATTRITION DISTRIBUTION ---")

print(df["Attrition"].value_counts())

print("\nAttrition Percentage:")
print(df["Attrition"].value_counts(normalize=True) * 100)


# 3. Check constant columns
print("\n--- CONSTANT COLUMNS ---")

for column in df.columns:
    if df[column].nunique() == 1:
        print(column)


# 4. Check EmployeeNumber duplicates
print("\n--- EMPLOYEE NUMBER CHECK ---")

print(df["EmployeeNumber"].duplicated().sum())


# 5. Numerical summary
print("\n--- STATISTICAL SUMMARY ---")

print(df.describe())