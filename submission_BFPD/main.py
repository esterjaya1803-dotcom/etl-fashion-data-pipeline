from utils.extract import extract
from utils.transform import transform
from utils.load import load_csv, load_google_sheets
import pandas as pd

def validate(data):
    df = pd.DataFrame(data)

    print("\n=== DATA VALIDATION ===")
    print("Jumlah data:", len(df))
    print("Missing values:\n", df.isnull().sum())
    print("Duplikat:", df.duplicated().sum())

    return df

def main():
    print("Memulai ETL Pipeline")

    raw_data = extract()
    print(f"Jumlah data hasil extract: {len(raw_data)}")

    if not raw_data:
        print("Data kosong, hentikan pipeline")
        return

    clean_data = transform(raw_data)
    print(f"Jumlah data setelah transform: {len(clean_data)}")

    df = validate(clean_data)

    # ===== LOAD =====
    load_csv(df)
    load_google_sheets(df)   

    print("ETL selesai")

if __name__ == "__main__":
    main()