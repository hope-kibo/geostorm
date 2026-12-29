from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class Measurement:
    """One solar wind reading, independent of any provider's format."""

    time: datetime
    source: str
    speed_km_s: float | None
    density_cm3: float | None
    bz_nt: float | None = None
