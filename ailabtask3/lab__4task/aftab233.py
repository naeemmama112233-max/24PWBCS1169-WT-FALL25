import pandas as pd

# Task 1: Load & Explore
df = pd.read_csv("student.csv")

# First 10 rows
print(df.head(10))

# Summary statistics
print(df.describe())

# Column names
print(df.columns)

# Data types
print(df.dtypes)
