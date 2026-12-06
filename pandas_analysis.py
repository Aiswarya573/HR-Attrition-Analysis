
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# 1. Load dataset
df = pd.read_csv("../Dataset/HR_Analytics_Final.csv")

# 2. Explore dataset
print("First 5 rows:")
print(df.head())

print("\nDataset Shape:")
print(df.shape)

print("\nDataset Information:")
df.info()

# 3. Missing values
print("\nMissing Values:")
print(df.isnull().sum())

# 4. Duplicate records
print("\nDuplicate Records:")
print(df.duplicated().sum())

# 5. Data types
print("\nData Types:")
print(df.dtypes)

# 6. Attrition analysis
total = len(df)
left = (df["Attrition"] == "Yes").sum()

rate = (left / total) * 100

print("\nTotal Employees:", total)
print("Employees Left:", left)
print("Attrition Rate:", round(rate, 2), "%")

# 7. Department analysis
print("\nDepartment-wise Employees:")
print(df.groupby("Department").size())

# 8. Average salary
print("\nAverage Salary:")
print(df.groupby("Attrition")["MonthlyIncome"].mean())

# 9. Save cleaned dataset
df.to_csv(
    "../Dataset/HR_Attrition_Cleaned.csv",
    index=False
)

print("\nCleaned dataset saved successfully!")

# 10. Department attrition chart
department_attrition = df[
    df["Attrition"] == "Yes"
].groupby("Department").size()

department_attrition.plot(kind="bar")
plt.title("Department-wise Attrition")
plt.xlabel("Department")
plt.ylabel("Employees Left")
plt.tight_layout()
plt.show()
