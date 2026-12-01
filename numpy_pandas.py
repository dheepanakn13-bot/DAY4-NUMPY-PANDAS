
import numpy as np
import pandas as pd
import os

os.makedirs("data", exist_ok=True)

print("DAY 4 - PYTHON FOR DATA: NUMPY AND PANDAS")

print("\n1. NUMPY ARRAY CREATION")

arr = np.array([10, 20, 30, 40, 50])
matrix = np.array([[1, 2, 3], [4, 5, 6]])

print("Array:", arr)
print("Matrix:\n", matrix)
print("Shape:", matrix.shape)
print("First element:", arr[0])
print("Slicing:", arr[1:4])

print("\n2. VECTORIZED OPERATIONS AND BROADCASTING")

print("Addition:", arr + 5)
print("Multiplication:", arr * 2)
print("Square:", arr ** 2)

print("Broadcasting:\n", matrix + np.array([10, 20, 30]))

print("\n3. BASIC STATISTICS")

numbers = np.array([10, 20, 30, 40, 50])

print("Mean:", np.mean(numbers))
print("Median:", np.median(numbers))
print("Standard Deviation:", np.std(numbers))
print("Minimum:", np.min(numbers))
print("Maximum:", np.max(numbers))

print("\n4. PANDAS SERIES")

series = pd.Series([85, 90, 78, 95])
print(series)

print("\n5. PANDAS DATAFRAME")

students = pd.DataFrame({
    "Name": ["Arun", "Bala", "Charan", "David"],
    "Mark": [85, 90, 78, 95],
    "Department": ["AIML", "CSE", "AIML", "IT"]
})

print(students)

print("\n6. LOADING PUBLIC CSV DATASET")

url = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/tips.csv"

df = pd.read_csv(url)
df.to_excel("data/tips.xlsx", index=False)

excel_data = pd.read_excel("data/tips.xlsx")

print("\nReading Excel file:")
print(excel_data.head())
df.to_csv("data/tips.csv", index=False)

print("Dataset loaded successfully")
print(df.head())

print("\n7. DATA INFORMATION")

df.info()

print("\nDataset Description:")
print(df.describe())

print("\nFirst 5 rows:")
print(df.head())

print("\nFirst 5 rows using iloc:")
print(df.iloc[:5])

print("\nSelecting columns:")
print(df[["total_bill", "tip", "day"]].head())

print("\nSelecting rows using loc:")
print(df.loc[0:4, ["total_bill", "tip"]])

print("\n8. FILTERING AND SORTING")

filtered = df[df["total_bill"] > 20]
print("Bills above 20:")
print(filtered.head())

sorted_data = df.sort_values(by="total_bill", ascending=False)
print("Sorted bills:")
print(sorted_data.head())

print("\n9. ADDING DERIVED COLUMN")

df["tip_percentage"] = (df["tip"] / df["total_bill"]) * 100
print(df[["total_bill", "tip", "tip_percentage"]].head())

print("\n10. GROUPBY AND AGGREGATION")

print("\nAverage bill by day:")
print(df.groupby("day")["total_bill"].mean())

print("\nTotal bill and average tip by day:")
print(df.groupby("day").agg({
    "total_bill": "sum",
    "tip": "mean"
}))

print("\n11. HANDLING MISSING VALUES")

print("Missing values:")
print(df.isnull().sum())

print("\nRows after dropna:")
print(df.dropna().head())

df["total_bill"] = df["total_bill"].fillna(df["total_bill"].median())
df["tip"] = df["tip"].fillna(df["tip"].median())

for column in ["sex", "smoker", "day", "time"]:
    df[column] = df[column].fillna(df[column].mode()[0])

print("\nMissing values after cleaning:")
print(df.isnull().sum())

print("\n12. FIVE DATASET QUESTIONS AND ANSWERS")

print("Q1. How many records are in the dataset?")
print(len(df))

print("\nQ2. What is the average total bill?")
print(df["total_bill"].mean())

print("\nQ3. Which day has the highest total sales?")
print(df.groupby("day")["total_bill"].sum().idxmax())

print("\nQ4. What is the maximum tip?")
print(df["tip"].max())

print("\nQ5. What is the average tip percentage?")
print(df["tip_percentage"].mean())

print("\n13. SAVING CLEANED DATASET")

df.to_csv("data/clean.csv", index=False)

print("Cleaned dataset saved as data/clean.csv")

print("\nDAY 4 TASKS COMPLETED SUCCESSFULLY")
