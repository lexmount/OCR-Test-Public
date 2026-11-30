"""Public OCR integration fixture for the repository's job naming rule."""


def exported_job_name() -> str:
    """Return a supported job name for the test consumer."""
    return "ocr_public_smoke"
