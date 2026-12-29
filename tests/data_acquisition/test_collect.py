from datetime import datetime, timezone

from data_acquisition.application.collect_solar_wind import CollectSolarWind
from data_acquisition.domain.cleaner import MeasurementCleaner
from data_acquisition.domain.measurement import Measurement


class FakeProvider:
    def fetch(self):
        reading = Measurement(datetime(2026, 12, 27, tzinfo=timezone.utc), "SOLAR1", 400.0, 4.0)
        return [reading, reading]


class MemoryRepository:
    def save(self, items):
        self.saved = items


def test_collected_data_is_cleaned():
    assert len(CollectSolarWind(FakeProvider(), MeasurementCleaner(), MemoryRepository()).run()) == 1
