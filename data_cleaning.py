import pandas as pd
import numpy as np

data = {
    "Name": ["Rahul", "Amit", "Priya", "Riya", "Suman"],
    "Age": [22, np.nan, 24, 23, np.nan],
    "Salary": [25000, 30000, np.nan, 28000, 35000],
    "City": ["Kolkata", "Delhi", "Mumbai", np.nan, "Kolkata"]
}

df = pd.DataFrame(data)

print("Original Dataset:")
print(df)

print("\nMissing Values:")
print(df.isnull().sum())

df["Age"] = df["Age"].fillna(df["Age"].mean())
df["Salary"] = df["Salary"].fillna(df["Salary"].mean())
df["City"] = df["City"].fillna(df["City"].mode()[0])

print("\nCleaned Dataset:")
print(df)

df.to_csv("cleaned_data.csv", index=False)

print("\nCleaned data saved successfully!")