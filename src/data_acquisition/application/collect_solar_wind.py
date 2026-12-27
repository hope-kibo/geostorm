from typing import Protocol

from ..domain.cleaner import MeasurementCleaner
from ..domain.measurement import Measurement


class SolarWindProvider(Protocol):
    """Port: any source of solar wind measurements."""

    def fetch(self) -> list[Measurement]: ...


class CollectSolarWind:
    """Use case: fetch readings from a provider and clean them."""

    def __init__(self, provider: SolarWindProvider, cleaner: MeasurementCleaner):
        self._provider = provider
        self._cleaner = cleaner

    def run(self) -> list[Measurement]:
        return self._cleaner.clean(self._provider.fetch())
