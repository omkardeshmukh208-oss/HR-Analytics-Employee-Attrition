
import pandas as pd

# Load cleaned dataset
df = pd.read_csv("dataset/cleaned_hr_employee_attrition.csv")

print("\n========== HR ANALYTICS ==========")

# 1. Total Employees
total_employees = df["EmployeeNumber"].nunique()

# 2. Employees who left
employees_left = (df["Attrition"] == "Yes").sum()

# 3. Employees who stayed
employees_stayed = (df["Attrition"] == "No").sum()

# 4. Attrition Rate
attrition_rate = (employees_left / total_employees) * 100

print("\n--- Employee Overview ---")
print("Total Employees:", total_employees)
print("Employees Left:", employees_left)
print("Employees Stayed:", employees_stayed)
print(f"Attrition Rate: {attrition_rate:.2f}%")

# 5. Attrition by Department
print("\n--- Attrition by Department ---")
print(
    df.groupby("Department")["Attrition"]
    .apply(lambda x: (x == "Yes").sum())
)

# 6. Attrition by Gender
print("\n--- Attrition by Gender ---")
print(
    df.groupby("Gender")["Attrition"]
    .apply(lambda x: (x == "Yes").sum())
)

# 7. Attrition by Overtime
print("\n--- Attrition by Overtime ---")
print(
    df.groupby("OverTime")["Attrition"]
    .apply(lambda x: (x == "Yes").sum())
)

# 8. Average Monthly Income
print("\n--- Average Monthly Income ---")
print(
    df.groupby("Attrition")["MonthlyIncome"].mean()
)

# 9. Average Age
print("\n--- Average Age ---")
print(
    df.groupby("Attrition")["Age"].mean()
)

# 10. Attrition by Job Satisfaction
print("\n--- Attrition by Job Satisfaction ---")
print(
    df.groupby("JobSatisfaction")["Attrition"]
    .apply(lambda x: (x == "Yes").sum())
)

print("\n========== EDA COMPLETED ==========")
