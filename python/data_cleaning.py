
import pandas as pd
import os

# File paths
input_file = "dataset/WA_Fn-UseC_-HR-Employee-Attrition.csv"
output_file = "dataset/cleaned_hr_employee_attrition.csv"

# Load dataset
df = pd.read_csv(input_file)

print("Original Dataset Shape:", df.shape)

# Remove unnecessary constant columns
columns_to_remove = [
    "EmployeeCount",
    "Over18",
    "StandardHours"
]

df.drop(columns=columns_to_remove, inplace=True)

# Check employee ID duplicates
df.drop_duplicates(subset=["EmployeeNumber"], inplace=True)

# Standardize column names
df.columns = df.columns.str.strip()

# Save cleaned dataset
df.to_csv(output_file, index=False)

print("\nData Cleaning Completed Successfully!")
print("Cleaned Dataset Shape:", df.shape)
print("Missing Values:", df.isnull().sum().sum())
print("Duplicate Employee IDs:", df["EmployeeNumber"].duplicated().sum())
print("Saved to:", output_file)
