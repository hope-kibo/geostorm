from typing import Protocol

from ..domain.kp import KpRecord


class KpRepository(Protocol):
    """Port: storage for merged Kp records."""

    def save(self, records: list[KpRecord]) -> None: ...

    def latest(self, limit: int) -> list[KpRecord]: ...
