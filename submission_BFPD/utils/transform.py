import pandas as pd
import re

def transform(data):

    # ===== HANDLE DATA KOSONG =====
    if not data:
        print("Data kosong dari extract!")
        return []

    df = pd.DataFrame(data)

    # ===== CLEAN TITLE =====
    df = df[df["Title"].notna()]
    df = df[df["Title"] != "Unknown Product"]

    # ===== CLEAN PRICE (USD → FLOAT → RUPIAH) =====
    df["Price"] = df["Price"].astype(str)
    df["Price"] = df["Price"].str.replace("$", "", regex=False)
    df["Price"] = df["Price"].str.replace(",", "", regex=False)

    df["Price"] = pd.to_numeric(df["Price"], errors="coerce")
    df = df[df["Price"].notna()]

    # convert ke Rupiah
    df["Price"] = df["Price"] * 16000

    # ===== CLEAN RATING =====
    df["Rating"] = df["Rating"].astype(str)
    df["Rating"] = df["Rating"].str.replace(",", ".")
    df["Rating"] = df["Rating"].str.extract(r"(\d+\.?\d*)")
    df["Rating"] = pd.to_numeric(df["Rating"], errors="coerce")
    df["Rating"] = df["Rating"].fillna(0)

    # ===== CLEAN COLORS =====
    df["Colors"] = df["Colors"].astype(str)
    df["Colors"] = df["Colors"].str.extract(r"(\d+)")
    df["Colors"] = pd.to_numeric(df["Colors"], errors="coerce")
    df["Colors"] = df["Colors"].fillna(1)

    # ===== CLEAN SIZE =====
    df["Size"] = df["Size"].astype(str)
    df["Size"] = df["Size"].str.replace("Size:", "", regex=False).str.strip()
    df["Size"] = df["Size"].replace("", "Unknown")

    # ===== CLEAN GENDER =====
    df["Gender"] = df["Gender"].astype(str)
    df["Gender"] = df["Gender"].str.replace("Gender:", "", regex=False).str.strip()
    df["Gender"] = df["Gender"].replace("", "Unknown")

    # ===== DROP DUPLIKAT =====
    df = df.drop_duplicates()

    # ===== RESET INDEX =====
    df = df.reset_index(drop=True)

    print(f"Jumlah data setelah transform: {len(df)}")

    return df