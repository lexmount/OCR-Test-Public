"""Public OCR integration fixture for the repository's job naming rule."""


def exported_job_name() -> str:
    """Return the deliberately noncompliant name for the diagnostic test."""
    return "public_smoke"
