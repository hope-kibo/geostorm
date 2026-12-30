from dataclasses import dataclass


@dataclass(frozen=True)
class SimulationParameters:
    """Constant solar wind conditions of one scenario."""

    speed_km_s: float
    density_cm3: float
    bz_nt: float
    duration_hours: int
    initial_dst_nt: float = 0.0

    def __post_init__(self):
        limits = {
            "speed_km_s": (200, 3000),
            "density_cm3": (0, 200),
            "bz_nt": (-100, 100),
            "duration_hours": (1, 168),
            "initial_dst_nt": (-500, 100),
        }
        for name, (low, high) in limits.items():
            if not low <= getattr(self, name) <= high:
                raise ValueError(f"{name} must be between {low} and {high}")
