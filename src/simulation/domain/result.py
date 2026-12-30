from dataclasses import dataclass


@dataclass(frozen=True)
class SimulationResult:
    """Hourly Dst values, starting at hour 0."""

    dst_nt: tuple[float, ...]

    @property
    def minimum(self) -> float:
        return min(self.dst_nt)

    @property
    def storm_level(self) -> str:
        for limit, level in ((-100, "intense"), (-50, "moderate"), (-30, "weak")):
            if self.minimum <= limit:
                return level
        return "quiet"
