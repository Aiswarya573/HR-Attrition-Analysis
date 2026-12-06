import pandas as pd

df = pd.read_csv("../Dataset/HR_Attrition_Cleaned.csv")
print("Dataset Shape:", df.shape)
print(df.head())

department_count = df.groupby("Department").size()
print(department_count)

attrition_count = df["Attrition"].value_counts()
print(attrition_count)

total_employees = len(df)
left_employees = len(df[df["Attrition"] == "Yes"])
attrition_rate = (left_employees / total_employees) * 100
print("Attrition Rate:", round(attrition_rate, 2), "%")

department_attrition = df.groupby("Department").agg(
    Total_Employees=("EmployeeNumber", "count"),
    Employees_Left=("Attrition", lambda x: (x == "Yes").sum())
)
department_attrition["Attrition_Rate"] = (
    department_attrition["Employees_Left"] /
    department_attrition["Total_Employees"]
) * 100
print(department_attrition)

salary_analysis = df.groupby("Attrition")["Monthly_Salary"].agg(
    ["mean", "min", "max"]
)
print(salary_analysis)

job_analysis = df[df["Attrition"] == "Yes"].groupby(
    "JobRole"
).size().sort_values(ascending=False)
print(job_analysis)

pivot = pd.pivot_table(
    df,
    index="Department",
    columns="Attrition",
    values="EmployeeNumber",
    aggfunc="count",
    fill_value=0
)
print(pivot)

department_attrition.to_csv(
    "department_attrition_summary.csv"
)
print("Analysis completed successfully!")