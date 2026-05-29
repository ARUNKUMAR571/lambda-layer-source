from src.validation import is_valid_email


def test_email_validation():
    assert is_valid_email("test@gmail.com") is True