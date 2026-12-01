"""Small source fixture for the public OCR production canary."""


def normalize_status(value: str) -> str:
    """Normalize a display status for matching."""
    return value.strip().lower()
