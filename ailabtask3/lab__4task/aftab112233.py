import pandas as pd

# Task 1: Load & Explore
df = pd.read_csv("student.csv")
print(df.head(10))
print(df.describe())
print(df.columns)
print(df.dtypes)

# Task 2: Data Selection
print(df[["Name", "Marks"]])
print(df.iloc[:5])
print(df.loc[:5])
print(df[df["Marks"] > 80])
print(df.iloc[2:7])

# Task 3: Sorting & Filtering
print(df.sort_values(by="Marks", ascending=False))
print(df.sort_values(by=["City", "Marks"], ascending=[True, False]))
print(df[(df["City"] == "Peshawar") & (df["Marks"] > 85)])

# Task 4: Add & Remove Columns
df["Grade"] = pd.cut(df["Marks"], bins=[0, 69, 84, 100], labels=["C", "B", "A"])
print(df)

# Task 5: Grouping & Aggregation
grouped = df.groupby("City")["Marks"].agg(["mean", "max"])
print(grouped)
print(df["City"].value_counts())

# Task 6: Export & Save
filtered = df[df["Marks"] > 80]
filtered.to_csv("top_students.csv", index=False)
verify = pd.read_csv("top_students.csv")
print(verify)
