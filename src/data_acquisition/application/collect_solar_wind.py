from typing import Protocol

from ..domain.cleaner import MeasurementCleaner
from ..domain.measurement import Measurement
from .solar_wind_repository import SolarWindRepository


class SolarWindProvider(Protocol):
    """Port: any source of solar wind measurements."""

    def fetch(self) -> list[Measurement]: ...


class CollectSolarWind:
    """Use case: fetch readings from a provider and clean them."""

    def __init__(self, provider: SolarWindProvider, cleaner: MeasurementCleaner,
                 repository: SolarWindRepository):
        self._provider = provider
        self._cleaner = cleaner
        self._repository = repository

    def run(self) -> list[Measurement]:
        items = self._cleaner.clean(self._provider.fetch())
        self._repository.save(items)
        return items
