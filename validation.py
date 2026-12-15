"""Input validation helpers. These validate record completeness, not safety."""
from datetime import date

def required_text(value: str, field_name: str) -> str:
    cleaned = (value or "").strip()
    if not cleaned:
        raise ValueError(f"{field_name} is required.")
    return cleaned

def validate_rating(value: int, field_name: str) -> int:
    if value not in (1, 2, 3, 4, 5):
        raise ValueError(f"{field_name} must be between 1 and 5.")
    return value

def validate_review_date(value: date) -> date:
    if not isinstance(value, date):
        raise ValueError("A valid review date is required.")
    return value
