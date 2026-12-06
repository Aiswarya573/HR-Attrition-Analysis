
import pandas as pd

# 1. Load dataset
df = pd.read_csv("../Dataset/HR_Analytics_Final.csv")

print("Original Shape:", df.shape)

# 2. Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# 3. Handle missing values only if present
if df["MonthlyIncome"].isnull().any():
    df["MonthlyIncome"] = df["MonthlyIncome"].fillna(
        df["MonthlyIncome"].median()
    )

# 4. Remove duplicates
df = df.drop_duplicates()

# 5. Replace Attrition values
df["Attrition_Status"] = df["Attrition"].replace({
    "Yes": 1,
    "No": 0
})

# 6. Rename columns
df = df.rename(columns={
    "MonthlyIncome": "Monthly_Salary",
    "YearsAtCompany": "Company_Experience"
})

# 7. Create Experience Category
def experience_category(years):
    if years <= 2:
        return "Fresher"
    elif years <= 5:
        return "Mid Level"
    else:
        return "Experienced"

df["Experience_Category"] = df["Company_Experience"].apply(
    experience_category
)

# 8. Create Salary Category
df["Salary_Category"] = df["Monthly_Salary"].apply(
    lambda salary: "Low" if salary < 3000
    else "Medium" if salary < 7000
    else "High"
)

# 9. Final verification
print("\nFinal Shape:", df.shape)
print("\nFinal Columns:")
print(df.columns.tolist())

print("\nSample Output:")
print(df.head())

# 10. Export cleaned dataset
df.to_csv("../Dataset/HR_Attrition_Cleaned.csv", index=False)

print("\nCleaned Dataset Exported Successfully!")
