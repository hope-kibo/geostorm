from .kp import KpReading, KpRecord


class KpReconciler:
    """Merges Kp readings from several providers into one record per interval."""

    PREFERRED = "GFZ"
    TOLERANCE = 0.34  # one step on the Kp scale

    def reconcile(self, readings: list[KpReading]) -> list[KpRecord]:
        by_time: dict = {}
        for reading in readings:
            if 0 <= reading.value <= 9:
                by_time.setdefault(reading.time, {})[reading.source] = reading.value
        return [self._merge(time, values) for time, values in sorted(by_time.items())]

    def _merge(self, time, values: dict[str, float]) -> KpRecord:
        chosen = values.get(self.PREFERRED, next(iter(values.values())))
        spread = max(values.values()) - min(values.values())
        return KpRecord(time, chosen, tuple(sorted(values)), spread > self.TOLERANCE)
