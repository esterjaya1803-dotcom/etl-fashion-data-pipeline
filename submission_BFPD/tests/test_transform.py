from utils.transform import transform

def test_transform_cleaning():
    sample_data = [{
        "Title": "Jacket",
        "Price": "$10",
        "Rating": "4.5 / 5",
        "Colors": "3 Colors",
        "Size": "Size: M",
        "Gender": "Gender: Men",
        "timestamp": "2024-01-01"
    }]

    df = transform(sample_data)

    assert df["Price"].iloc[0] == 160000
    assert df["Rating"].iloc[0] == 4.5
    assert df["Colors"].iloc[0] == 3
    assert df["Size"].iloc[0] == "M"
    assert df["Gender"].iloc[0] == "Men"