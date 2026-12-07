
from pathlib import Path
import pandas as pd

# 1. Define the dataset path
BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "data" / "raw" / "WA_Fn-UseC_-Telco-Customer-Churn.csv"

# 2. Verify that the dataset exists
if not DATA_PATH.exists():
    raise FileNotFoundError(f"Dataset not found: {DATA_PATH}")

# 3. Load the CSV file
df = pd.read_csv(DATA_PATH)

# 4. Inspect the dataset
print("\n--- DATASET SHAPE ---")
print(df.shape)

print("\n--- FIRST 5 ROWS ---")
print(df.head())

print("\n--- DATASET INFORMATION ---")
df.info()

print("\n--- TARGET DISTRIBUTION ---")
print(df["Churn"].value_counts())

print("\n--- MISSING VALUES ---")
print(df.isnull().sum())
