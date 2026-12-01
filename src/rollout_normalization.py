"""Small source fixture for testing the public OCR lifecycle."""


def display_label(value: str) -> str:
    """Collapse whitespace and normalize the label for lookup."""
    words = [word.casefold() for word in value.split()]
    return " ".join(words)
