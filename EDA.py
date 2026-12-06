import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("../Dataset/HR_Attrition_Cleaned.csv")
print(df.head())
print(df.shape)

department_attrition = pd.crosstab(
    df["Department"],
    df["Attrition"]
)
print(department_attrition)

department_attrition["Attrition_Rate"] = (
    department_attrition["Yes"] /
    (department_attrition["Yes"] + department_attrition["No"])
) * 100
print(department_attrition)

age_attrition = df[df["Attrition"] == "Yes"]
print(age_attrition["Age"].describe())

df["Age_Group"] = pd.cut(
    df["Age"],
    bins=[18, 25, 35, 45, 55, 65],
    labels=["18-25", "26-35", "36-45", "46-55", "56-65"]
)

age_analysis = pd.crosstab(
    df["Age_Group"],
    df["Attrition"]
)
print(age_analysis)

overtime_analysis = pd.crosstab(
    df["OverTime"],
    df["Attrition"]
)
print(overtime_analysis)

overtime_analysis["Attrition_Rate"] = (
    overtime_analysis["Yes"] /
    overtime_analysis.sum(axis=1)
) * 100
print(overtime_analysis)

jobrole_analysis = (
    df[df["Attrition"] == "Yes"]
    .groupby("JobRole")
    .size()
    .sort_values(ascending=False)
)
print(jobrole_analysis)

salary_analysis = df.groupby("Attrition")["Monthly_Salary"].agg(
    ["mean", "median", "min", "max"]
)

print(salary_analysis)

department_exits = (
    df[df["Attrition"] == "Yes"]
    .groupby("Department")
    .size()
)

department_exits.plot(kind="bar")
plt.title("Department-wise Employee Attrition")
plt.xlabel("Department")
plt.ylabel("Number of Employees Left")
plt.xticks(rotation=30)
plt.tight_layout()
plt.show()

overtime_analysis["Attrition_Rate"].plot(kind="bar")
plt.title("Overtime vs Attrition Rate")
plt.xlabel("Overtime")
plt.ylabel("Attrition Rate (%)")
plt.tight_layout()
plt.show()