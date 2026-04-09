import pandas as pd
import gspread
from google.oauth2.service_account import Credentials


# ===== 1. LOAD CSV =====
def load_csv(df, filename="products.csv"):
    try:
        df.to_csv(filename, index=False)
        print("Data berhasil disimpan ke CSV")
    except Exception as e:
        print("Error load CSV:", e)


# ===== 2. LOAD GOOGLE SHEETS =====
def load_google_sheets(df):
    try:
        scope = [
            "https://www.googleapis.com/auth/spreadsheets",
            "https://www.googleapis.com/auth/drive"
        ]

        creds = Credentials.from_service_account_file(
            "google-sheets-api.json", scopes=scope
        )

        client = gspread.authorize(creds)

        spreadsheet = client.open("ETL Fashion Dataset")
        sheet = spreadsheet.sheet1

        # FIX timestamp biar tidak error
        df = df.copy()
        df["timestamp"] = df["timestamp"].astype(str)

        # clear sheet
        sheet.clear()

        # convert ke list
        data = [df.columns.tolist()] + df.values.tolist()

        sheet.update("A1", data)

        print("Data berhasil dikirim ke Google Sheets")

    except FileNotFoundError:
        print("File google-sheets-api.json tidak ditemukan!")

    except gspread.exceptions.SpreadsheetNotFound:
        print("Spreadsheet tidak ditemukan! Pastikan nama & sharing sudah benar")

    except Exception as e:
        print("Error load Google Sheets:", e)