from datetime import datetime, timezone

from data_acquisition.application.collect_kp import CollectKp
from data_acquisition.domain.kp import KpReading
from data_acquisition.domain.kp_reconciler import KpReconciler


class Working:
    def fetch(self):
        return [KpReading(datetime(2026, 12, 28, tzinfo=timezone.utc), 1.0, "NOAA")]


class Broken:
    def fetch(self):
        raise RuntimeError("provider down")


class MemoryRepository:
    saved: list = []

    def save(self, records):
        self.saved = records


def test_saves_data_even_if_one_provider_fails():
    repository = MemoryRepository()
    CollectKp([Broken(), Working()], KpReconciler(), repository).run()
    assert repository.saved[0].sources == ("NOAA",)
