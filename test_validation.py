from datetime import date
import pytest
from chemsafe.validation import required_text, validate_rating, validate_review_date

def test_required_text_trims():
    assert required_text("  sample  ", "name") == "sample"

def test_required_text_rejects_empty():
    with pytest.raises(ValueError):
        required_text(" ", "name")

@pytest.mark.parametrize("value", [1,2,3,4,5])
def test_rating_accepts_range(value):
    assert validate_rating(value, "rating") == value

@pytest.mark.parametrize("value", [0,6,-1])
def test_rating_rejects_out_of_range(value):
    with pytest.raises(ValueError):
        validate_rating(value, "rating")

def test_review_date():
    assert validate_review_date(date(2027,1,1)) == date(2027,1,1)
