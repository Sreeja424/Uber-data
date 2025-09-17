import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

file_path = "C:/Users/sreeja/Downloads/archive (15)/healthcare_dataset.csv"
df = pd.read_csv(file_path)

print("Dataset Loaded Successfully")
print(df.head())

print("\n--- Dataset Info ---")
print(df.info())

print("\n--- Missing Values ---")
print(df.isnull().sum())

print("\n--- Basic Statistics ---")
print(df.describe(include="all"))

# Step 1: Handle Missing Values
if df["Billing Amount"].isnull().sum() > 0:
    df["Billing Amount"] = df["Billing Amount"].fillna(df["Billing Amount"].mean())

for col in ["Gender", "Blood Type", "Medical Condition", "Doctor", "Hospital", "Insurance Provider"]:
    if df[col].isnull().sum() > 0:
        df[col] = df[col].fillna(df[col].mode()[0])

# Step 2: Clean Text Columns
df["Name"] = df["Name"].str.title().str.strip()
df["Gender"] = df["Gender"].str.capitalize().replace({"M": "Male", "F": "Female"})
df["Hospital"] = df["Hospital"].str.title().str.strip()
df["Doctor"] = df["Doctor"].str.title().str.strip()
df["Insurance Provider"] = df["Insurance Provider"].str.title().str.strip()

# Step 3: Convert Dates
df["Date of Admission"] = pd.to_datetime(df["Date of Admission"], errors="coerce")
df["Discharge Date"] = pd.to_datetime(df["Discharge Date"], errors="coerce")
df["Length of Stay"] = (df["Discharge Date"] - df["Date of Admission"]).dt.days

# Step 4: Remove Duplicates
df = df.drop_duplicates()

# Step 5: Outlier Detection
plt.figure(figsize=(8,5))
sns.boxplot(x=df["Billing Amount"])
plt.title("Billing Amount Outliers")
plt.show()

# Step 6: Encode Categorical Variables
df = pd.get_dummies(df, columns=["Gender", "Admission Type"], drop_first=True)

# Step 7: Visualizations

# Age distribution
if "Age" in df.columns:
    df["Age"].plot(kind="hist", bins=20, color="lightgreen", edgecolor="black")
    plt.title("Age Distribution of Patients")
    plt.xlabel("Age")
    plt.ylabel("Frequency")
    plt.show()

# Top 5 Medical Conditions (instead of 'disease')
if "Medical Condition" in df.columns:
    df["Medical Condition"].value_counts().head(5).plot(kind="pie", autopct="%1.1f%%")
    plt.title("Top 5 Medical Conditions")
    plt.ylabel("")
    plt.show()

# Bar Chart – Admission Type Distribution
if "Admission Type" in df.columns:
    df["Admission Type"].value_counts().plot(kind="bar", color=["skyblue", "lightgreen", "salmon"])
    plt.title("Admission Type Distribution")
    plt.xlabel("Admission Type")
    plt.ylabel("Number of Patients")
    plt.xticks(rotation=45)
    plt.show()


    

# Step 8: Save Cleaned Dataset
output_path = "C:/Users/sreeja/Downloads/archive (15)/healthcare_dataset_cleaned.csv"
df.to_csv(output_path, index=False)

print("\n Cleaning & Visualization Completed. Cleaned file saved at:")
print(output_path)

