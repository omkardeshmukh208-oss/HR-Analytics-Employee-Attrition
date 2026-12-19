
import pandas as pd
import matplotlib.pyplot as plt
import os

df = pd.read_csv("dataset/cleaned_hr_employee_attrition.csv")

os.makedirs("images", exist_ok=True)

# 1. Employee Attrition Distribution
attrition_counts = df["Attrition"].value_counts()

plt.figure(figsize=(7, 5))
attrition_counts.plot(kind="bar")
plt.title("Employee Attrition Distribution")
plt.xlabel("Attrition")
plt.ylabel("Number of Employees")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("images/attrition_distribution.png")
plt.close()

# 2. Attrition by Department
department_attrition = df[df["Attrition"] == "Yes"].groupby("Department").size()

plt.figure(figsize=(8, 5))
department_attrition.plot(kind="bar")
plt.title("Employee Attrition by Department")
plt.xlabel("Department")
plt.ylabel("Employees Left")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("images/attrition_by_department.png")
plt.close()

# 3. Attrition by Overtime
overtime_attrition = df[df["Attrition"] == "Yes"].groupby("OverTime").size()

plt.figure(figsize=(7, 5))
overtime_attrition.plot(kind="bar")
plt.title("Employee Attrition by Overtime")
plt.xlabel("Overtime")
plt.ylabel("Employees Left")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("images/attrition_by_overtime.png")
plt.close()

# 4. Average Monthly Income by Attrition
income = df.groupby("Attrition")["MonthlyIncome"].mean()

plt.figure(figsize=(7, 5))
income.plot(kind="bar")
plt.title("Average Monthly Income by Attrition")
plt.xlabel("Attrition")
plt.ylabel("Average Monthly Income")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("images/income_by_attrition.png")
plt.close()

# 5. Attrition by Job Satisfaction
satisfaction_attrition = (
    df[df["Attrition"] == "Yes"]
    .groupby("JobSatisfaction")
    .size()
)

plt.figure(figsize=(7, 5))
satisfaction_attrition.plot(kind="bar")
plt.title("Attrition by Job Satisfaction")
plt.xlabel("Job Satisfaction (1 = Low, 4 = High)")
plt.ylabel("Employees Left")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("images/attrition_by_satisfaction.png")
plt.close()

print("All 5 HR visualizations created successfully!")
print("Check the images folder.")
