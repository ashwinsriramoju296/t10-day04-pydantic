import pytest
from upgrade import is_valid_email, normalize_email


def test_valid_emails():
    assert is_valid_email("a@b.com") is True
    assert is_valid_email("user.name+tag@example.co.uk") is True


def test_invalid_emails():
    assert is_valid_email("nope") is False
    assert is_valid_email("a@b") is False
    assert is_valid_email(123) is False
    assert is_valid_email("a@b.c") is False  # tld one char? actually 1 char invalid by {2,}


def test_normalize():
    assert normalize_email("User@Example.COM") == "User@example.com"


def test_normalize_invalid():
    with pytest.raises(ValueError):
        normalize_email("bad")
