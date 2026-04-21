# Import libraries
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
url = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/tips.csv"
df = pd.read_csv(url)

# Show first 5 rows
print("First 5 rows:")
print(df.head())

# Dataset info
print("\nDataset Info:")
print(df.info())

# Summary statistics
print("\nSummary:")
print(df.describe())

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# --- Visualization ---

# Total bill distribution
plt.figure()
sns.histplot(df['total_bill'], kde=True)
plt.title("Total Bill Distribution")
plt.show()

# Tips by gender
plt.figure()
sns.barplot(x='sex', y='tip', data=df)
plt.title("Average Tips by Gender")
plt.show()

# Relationship between total bill and tip
plt.figure()
sns.scatterplot(x='total_bill', y='tip', data=df)
plt.title("Total Bill vs Tip")
plt.show()
