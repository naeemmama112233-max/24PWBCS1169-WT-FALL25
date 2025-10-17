import pandas as pd

# Task 1: Load & Explore

# student.csv file load kar rahe hain
df = pd.read_csv("student.csv")

# Pehle 10 rows show karna
print("First 10 Rows:\n", df.head(10))

# Summary statistics
print("\nSummary Statistics:\n", df.describe())

# Column names
print("\nColumn Names:\n", df.columns)

# Data types
print("\nData Types:\n", df.dtypes)
