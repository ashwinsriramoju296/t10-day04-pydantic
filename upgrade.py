"""Strict email validator.

Upgrade added in fork t10-day04-pydantic (upstream pydantic/pydantic, MIT).
"""
import re
from typing import Any

_EMAIL_RE = re.compile(r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$")


def is_valid_email(value: Any) -> bool:
    if not isinstance(value, str):
        return False
    if len(value) > 254:
        return False
    return bool(_EMAIL_RE.match(value))


def normalize_email(value: str) -> str:
    if not is_valid_email(value):
        raise ValueError(f"invalid email: {value!r}")
    local, domain = value.rsplit("@", 1)
    return f"{local}@{domain.lower()}"
