from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class KpReading:
    """Kp for one 3-hour interval, as reported by one provider."""

    time: datetime
    value: float
    source: str


@dataclass(frozen=True)
class KpRecord:
    """The merged value for one interval."""

    time: datetime
    value: float
    sources: tuple[str, ...]
    disagreement: bool
