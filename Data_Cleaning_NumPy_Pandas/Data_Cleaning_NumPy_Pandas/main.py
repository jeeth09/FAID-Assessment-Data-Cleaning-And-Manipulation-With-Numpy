
import pandas as pd
import numpy as np
import os


# STEP 1: Load the Titanic dataset
df = pd.read_csv("data/titanic.csv")

print("\n1. ORIGINAL DATASET")
print(df.head())


# STEP 2: Inspect dataset structure
print("\n2. DATASET INFORMATION")

print("Shape:", df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

print("\nData Types:")
print(df.dtypes)

print("\nMissing Values:")
print(df.isnull().sum())


# STEP 3: Remove duplicate records
print("\n3. REMOVE DUPLICATES")

print("Duplicates before:", df.duplicated().sum())

df = df.drop_duplicates()

print("Duplicates after:", df.duplicated().sum())


# STEP 4: Correct data types
print("\n4. CORRECT DATA TYPES")

# Convert numerical columns into numeric types
df["age"] = pd.to_numeric(df["age"], errors="coerce")
df["fare"] = pd.to_numeric(df["fare"], errors="coerce")
df["pclass"] = pd.to_numeric(df["pclass"], errors="coerce")
df["survived"] = pd.to_numeric(df["survived"], errors="coerce")

# Convert categorical columns into string types
df["sex"] = df["sex"].astype("string")
df["embarked"] = df["embarked"].astype("string")

print(df.dtypes)


# STEP 5: Handle missing values
print("\n5. HANDLE MISSING VALUES")

# Fill numerical missing values with median
df["age"] = df["age"].fillna(df["age"].median())
df["fare"] = df["fare"].fillna(df["fare"].median())

# Fill categorical missing values with mode
for column in ["embarked", "embark_town"]:
    df[column] = df[column].fillna(df[column].mode()[0])

# Fill missing deck values
df["deck"] = df["deck"].fillna("Unknown")

print("\nMissing values after cleaning:")
print(df.isnull().sum())


# STEP 6: Filter passenger records
print("\n6. FILTERING DATA")

# Select passengers who survived
survivors = df[df["survived"] == 1]

print("\nSurvived Passengers:")
print(survivors[["who", "sex", "age", "fare"]].head())

# Select first-class passengers
first_class = df[df["pclass"] == 1]

print("\nFirst Class Passengers:")
print(first_class[["who", "pclass", "fare"]].head())


# STEP 7: Sort passenger records
print("\n7. SORTING DATA")

sorted_data = df.sort_values(
    by="fare",
    ascending=False
)

print("\nPassengers with Highest Fares:")
print(sorted_data[["who", "fare"]].head(10))


# STEP 8: Group and aggregate data
print("\n8. GROUPING AND AGGREGATION")

survival_summary = df.groupby("sex").agg(
    total_passengers=("survived", "count"),
    survived=("survived", "sum"),
    average_age=("age", "mean"),
    average_fare=("fare", "mean"),
    survival_rate=("survived", "mean")
)

survival_summary["survival_rate"] *= 100

print("\nSurvival Summary:")
print(survival_summary.round(2))


# STEP 9: NumPy vectorised calculation
print("\n9. NUMPY VECTORIZED CALCULATION")

fares = df["fare"].to_numpy()

# Increase each fare by 10%
vectorized_result = fares * 1.10

print("First 5 vectorised results:")
print(vectorized_result[:5])


# STEP 10: Equivalent Python loop calculation
print("\n10. PYTHON LOOP CALCULATION")

loop_result = []

for fare in fares:
    loop_result.append(fare * 1.10)

print("First 5 loop results:")
print(loop_result[:5])


# STEP 11: Compare both calculations
print("\n11. COMPARISON")

print(
    "Both results are equal:",
    np.allclose(vectorized_result, loop_result)
)

print("Total records processed:", len(fares))


# STEP 12: Save output files
print("\n12. SAVE OUTPUT FILES")

os.makedirs("output", exist_ok=True)

df.to_csv(
    "output/cleaned_titanic.csv",
    index=False
)

survival_summary.to_csv(
    "output/survival_summary.csv"
)

print("Cleaned dataset saved successfully.")
print("Survival summary saved successfully.")

print("\nDATA CLEANING AND ANALYSIS COMPLETED!")
