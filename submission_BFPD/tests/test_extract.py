from utils.extract import extract

def test_extract_not_empty():
    data = extract()
    assert len(data) > 0

def test_extract_structure():
    data = extract()
    sample = data[0]

    assert "Title" in sample
    assert "Price" in sample
    assert "Rating" in sample
    assert "Colors" in sample
    assert "Size" in sample
    assert "Gender" in sample