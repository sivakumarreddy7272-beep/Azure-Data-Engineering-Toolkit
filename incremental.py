from datetime import datetime
from typing import Optional


def next_watermark(
    current_watermark: Optional[datetime],
    batch_max_timestamp: Optional[datetime],
) -> Optional[datetime]:
    """Return the safe next watermark; never move it backwards."""
    if batch_max_timestamp is None:
        return current_watermark
    if current_watermark is None:
        return batch_max_timestamp
    return max(current_watermark, batch_max_timestamp)
