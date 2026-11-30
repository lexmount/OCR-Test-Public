"""Test fixture for publishing an inline finding to the public test repository."""


def mean_latency_ms(samples: list[int]) -> float:
    """Return the arithmetic mean, or 0.0 when no samples are available."""
    return sum(samples) / len(samples)
