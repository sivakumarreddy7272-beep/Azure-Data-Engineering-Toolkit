from datetime import datetime, timezone
from azure_data_toolkit.incremental import next_watermark


def test_watermark_advances():
    old = datetime(2026, 1, 1, tzinfo=timezone.utc)
    new = datetime(2026, 1, 2, tzinfo=timezone.utc)
    assert next_watermark(old, new) == new


def test_watermark_does_not_move_backwards():
    old = datetime(2026, 1, 2, tzinfo=timezone.utc)
    earlier = datetime(2026, 1, 1, tzinfo=timezone.utc)
    assert next_watermark(old, earlier) == old


def test_empty_batch_keeps_current_watermark():
    old = datetime(2026, 1, 2, tzinfo=timezone.utc)
    assert next_watermark(old, None) == old
