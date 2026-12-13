
import pandas as pd
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATASET_PATH = PROJECT_ROOT / "data" / "college_faq.csv"


def load_dataset():

    if not DATASET_PATH.exists():
        raise FileNotFoundError(f"Dataset not found: {DATASET_PATH}")

    df = pd.read_csv(DATASET_PATH)

    # Normalize column names
    df.columns = df.columns.str.strip().str.lower()

    # Check required columns
    required_columns = ["question", "answer"]

    for column in required_columns:
        if column not in df.columns:
            raise ValueError(f"Missing required column: {column}")

    # Keep only required columns
    df = df[required_columns].copy()

    # Remove leading and trailing spaces
    for column in required_columns:
        df[column] = df[column].astype("string").str.strip()

    # Convert empty strings into missing values
    df = df.replace(r"^\s*$", pd.NA, regex=True)

    # Remove rows with missing question or answer
    df = df.dropna(subset=required_columns)

    # Remove duplicate records
    df = df.drop_duplicates(subset=required_columns)

    # Reset row numbering
    df = df.reset_index(drop=True)

    print("\n========== CLEAN DATASET ==========")
    print("Total records:", len(df))
    print("Columns:", df.columns.tolist())
    print("\nFirst 5 records:")
    print(df.head().to_string(index=False))
    print("\nMissing values:")
    print(df.isnull().sum())
    print("\nDuplicate rows:", df.duplicated().sum())
    print("===================================\n")

    return df


if __name__ == "__main__":
    load_dataset()
