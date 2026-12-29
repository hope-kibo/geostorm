from typing import Protocol

from ..domain.measurement import Measurement


class SolarWindRepository(Protocol):
    """Port: storage for solar wind measurements."""

    def save(self, items: list[Measurement]) -> None: ...

    def latest(self, limit: int) -> list[Measurement]: ...
