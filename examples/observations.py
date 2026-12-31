"""Check ordered timestamps in a synthetic feed. Standard library only."""

from datetime import datetime, timedelta, timezone
from typing import Iterable


def missing_intervals(times: Iterable[datetime], step: timedelta) -> int:
    """Count missing steps in a single uninterrupted sampling window."""
    if step <= timedelta(0):
        raise ValueError("Expected a positive sampling interval")

    previous = None
    missing = 0
    for stamp in times:
        if stamp.utcoffset() is None:
            raise ValueError("Expected timezone-aware observations")
        current = stamp.astimezone(timezone.utc)
        if previous is not None:
            count, remainder = divmod(current - previous, step)
            if count <= 0:
                raise ValueError("Duplicate or out-of-order timestamp")
            if remainder:
                raise ValueError("Observation falls off the sampling grid")
            missing += count - 1
        previous = current
    if previous is None:
        raise ValueError("No observations supplied")
    return missing


if __name__ == "__main__":
    start = datetime(2025, 1, 1, tzinfo=timezone.utc)
    interval = timedelta(minutes=5)
    sample = (start + k * interval for k in (0, 1, 3, 4))
    print(missing_intervals(sample, interval))  # 1
