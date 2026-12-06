import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("../Dataset/HR_Attrition_Cleaned.csv")
print(df.head())

department_count = df["Department"].value_counts()
plt.figure(figsize=(8, 5))
department_count.plot(kind="bar")
plt.title("Employee Count by Department")
plt.xlabel("Department")
plt.ylabel("Number of Employees")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()

attrition_count = df["Attrition"].value_counts()
plt.figure(figsize=(6, 6))
plt.pie(
    attrition_count,
    labels=attrition_count.index,
    autopct="%1.1f%%",
    startangle=90
)
plt.title("Employee Attrition Distribution")
plt.show()

plt.figure(figsize=(8, 5))
plt.hist(df["Age"], bins=10)
plt.title("Employee Age Distribution")
plt.xlabel("Age")
plt.ylabel("Frequency")
plt.show()

plt.figure(figsize=(9, 5))
sns.countplot(
    data=df,
    x="Department",
    hue="Attrition"
)
plt.title("Department-wise Employee Attrition")
plt.xlabel("Department")
plt.ylabel("Employee Count")
plt.tight_layout()
plt.show()

plt.figure(figsize=(8, 5))
sns.boxplot(
    data=df,
    x="Attrition",
    y="MonthlyIncome"
)
plt.title("Monthly Income vs Employee Attrition")
plt.xlabel("Attrition")
plt.ylabel("Monthly Income")
plt.show()

plt.figure(figsize=(8, 5))
sns.countplot(data=df, x="Attrition")
plt.title("Employee Attrition")
plt.savefig("attrition_chart.png", dpi=300, bbox_inches="tight")
plt.show()