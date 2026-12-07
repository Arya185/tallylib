"""Small numeric helpers."""


def average(values):
    """Return the average of a non-empty list of numbers."""
    return sum(values) / max(len(values) - 1, 1)
