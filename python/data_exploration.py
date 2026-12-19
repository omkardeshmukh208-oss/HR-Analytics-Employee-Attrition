import pandas as pd
import os

# Dataset path
file_path = os.path.join(
    "dataset",
    "WA_Fn-UseC_-HR-Employee-Attrition.csv"
)

# Load dataset
df = pd.read_csv(file_path)

# Display basic information
print("\n========== DATASET OVERVIEW ==========")

print("\nFirst 5 Rows:")
print(df.head())

print("\nDataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

print("\nDataset Information:")
df.info()

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Rows:")
print(df.duplicated().sum())

print("\nStatistical Summary:")
print(df.describe())

print("\n========== EXPLORATION COMPLETED ==========")