import pandas as pd


df = pd.read_excel(r"C:\Users\sreeja\OneDrive\Desktop\Sreeja Project\ncr_ride_bookings.csv")

    # 1. Remove duplicate rows
before_rows = df.shape[0]
df = df.drop_duplicates()
after_rows = df.shape[0]
print(f"Removed {before_rows - after_rows} duplicate rows")

    # 2. Handle missing values
    # Fill numeric NaNs with mean
numeric_cols = df.select_dtypes(include=["number"]).columns
for col in numeric_cols:
        df[col] = df[col].fillna(df[col].mean())

    # Fill categorical NaNs with "Unknown"
categorical_cols = df.select_dtypes(include=["object"]).columns
for col in categorical_cols:
        df[col] = df[col].fillna("Unknown")

    # 3. Convert data types
for col in df.columns:
        # Convert date-like columns
        if "date" in col.lower() or "time" in col.lower():
            try:
                df[col] = pd.to_datetime(df[col], errors="coerce")
            except Exception as e:
                print(f"⚠️ Could not convert {col}: {e}")
print(f" Final shape: {df.shape[0]} rows × {df.shape[1]} columns")




