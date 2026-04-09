import os
import pandas as pd
from utils.load import load_csv

def test_load_csv():
    df = pd.DataFrame({
        "Title": ["Test"],
        "Price": [10000],
        "Rating": [4.5],
        "Colors": [3],
        "Size": ["M"],
        "Gender": ["Men"],
        "timestamp": ["2024"]
    })

    load_csv(df)

    assert os.path.exists("products.csv")