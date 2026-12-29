from dataclasses import replace

from .measurement import Measurement


class MeasurementCleaner:
    """Removes impossible values and duplicate readings."""

    def clean(self, items: list[Measurement]) -> list[Measurement]:
        unique: dict[tuple, Measurement] = {}
        for item in items:
            checked = replace(
                item,
                speed_km_s=self._positive(item.speed_km_s),
                density_cm3=self._non_negative(item.density_cm3),
                bz_nt=self._field(item.bz_nt),
            )
            if (checked.speed_km_s, checked.density_cm3, checked.bz_nt) == (None, None, None):
                continue
            unique[(checked.time, checked.source)] = checked
        return sorted(unique.values(), key=lambda m: (m.time, m.source))

    @staticmethod
    def _field(value: float | None) -> float | None:
        return value if value is not None and abs(value) < 1000 else None

    @staticmethod
    def _positive(value: float | None) -> float | None:
        return value if value is not None and value > 0 else None

    @staticmethod
    def _non_negative(value: float | None) -> float | None:
        return value if value is not None and value >= 0 else None
