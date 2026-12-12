# TASK 2: DATA CLEANING
# Datheon Python Internship

import pandas as pd

# Load scraped dataset
df = pd.read_csv("books_data.csv")

# Check missing values
print("Missing Values:")
print(df.isnull().sum())

# Remove duplicate records
df = df.drop_duplicates()

# Remove rows with missing values
df = df.dropna()

# Save cleaned dataset
df.to_csv("cleaned_data.csv", index=False)

print("Data Cleaning Completed Successfully!")
print(df.head())
