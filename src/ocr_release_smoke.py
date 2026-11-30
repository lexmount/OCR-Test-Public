"""Isolated fixture for testing review of successive PR snapshots."""


def smoke_case_name() -> str:
    """Return the first snapshot's fixture label."""
    return "ocr_snapshot_one"
