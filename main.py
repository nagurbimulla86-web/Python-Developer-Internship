
import pandas as pd
import matplotlib.pyplot as plt

# Task 3: Data Analysis Project

# Create dataset
data = {
    "Date": [
        "2026-01-01", "2026-01-02",
        "2026-01-03", "2026-01-04",
        "2026-01-05", "2026-01-06",
        "2026-01-07", "2026-01-08",
        "2026-01-09", "2026-01-10"
    ],
    "Product": [
        "Laptop", "Mouse", "Keyboard",
        "Laptop", "Monitor", "Mouse",
        "Keyboard", "Laptop", "Monitor", "Mouse"
    ],
    "Quantity": [2, 5, 3, 1, 2, 4, 6, 1, 1, 7],
    "UnitPrice": [
        55000, 700, 1500, 55000, 12000,
        700, 1500, 55000, 12000, 700
    ],
    "City": [
        "Ongole", "Vijayawada", "Ongole",
        "Guntur", "Ongole", "Guntur",
        "Vijayawada", "Ongole", "Guntur", "Vijayawada"
    ]
}

df = pd.DataFrame(data)

# 1. Display Data
print("ORIGINAL DATA")
print(df)

# 2. Data Cleaning
df = df.drop_duplicates()
df = df.dropna()
df["Date"] = pd.to_datetime(df["Date"])

df["TotalSales"] = df["Quantity"] * df["UnitPrice"]

# 3. Filtering
print("\nSALES ABOVE 5000")
print(df[df["TotalSales"] > 5000])

# 4. Grouping
print("\nTOTAL SALES BY PRODUCT")
print(df.groupby("Product")["TotalSales"].sum())

# 5. Summary Statistics
print("\nSUMMARY STATISTICS")
print(df.describe())

print("\nSALES BY CITY")
print(df.groupby("City")["TotalSales"].sum())

# 6. Insights
print("\nINSIGHTS")

print("Total Revenue:", df["TotalSales"].sum())

print("Top Product:",
df.groupby("Product")["TotalSales"].sum().idxmax())

print("Top City:",
df.groupby("City")["TotalSales"].sum().idxmax())

# 7. Graph
df.groupby("Product")["TotalSales"].sum().plot(kind="bar")

plt.title("Total Sales by Product")
plt.xlabel("Product")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.show()

print("\nTASK 3 COMPLETED SUCCESSFULLY")
