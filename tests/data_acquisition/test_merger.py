from datetime import datetime, timezone

from data_acquisition.application.solar_wind_merger import SolarWindMerger
from data_acquisition.domain.measurement import Measurement

T = datetime(2026, 12, 28, tzinfo=timezone.utc)


class Feed:
    def __init__(self, *items):
        self.items = list(items)

    def fetch(self):
        return self.items


def test_joins_plasma_and_magnetic_field():
    plasma = Feed(Measurement(T, "SOLAR1", 400.0, 5.0))
    magnetic = Feed(Measurement(T, "SOLAR1", None, None, -7.0))
    merged, = SolarWindMerger(plasma, magnetic).fetch()
    assert (merged.speed_km_s, merged.bz_nt) == (400.0, -7.0)
