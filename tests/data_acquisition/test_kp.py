from datetime import datetime, timezone

from data_acquisition.domain.kp import KpReading
from data_acquisition.domain.kp_reconciler import KpReconciler

T = datetime(2026, 12, 27, tzinfo=timezone.utc)


def test_merges_two_sources_and_prefers_gfz():
    record, = KpReconciler().reconcile([KpReading(T, 2.0, "NOAA"), KpReading(T, 2.333, "GFZ")])
    assert (record.value, record.sources, record.disagreement) == (2.333, ("GFZ", "NOAA"), False)


def test_flags_disagreement():
    record, = KpReconciler().reconcile([KpReading(T, 2.0, "NOAA"), KpReading(T, 4.0, "GFZ")])
    assert record.disagreement


def test_ignores_impossible_values():
    assert KpReconciler().reconcile([KpReading(T, -1, "NOAA")]) == []
