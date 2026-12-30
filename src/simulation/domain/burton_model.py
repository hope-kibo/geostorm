import math

from .parameters import SimulationParameters
from .result import SimulationResult


class BurtonModel:
    """Burton equation with O'Brien-McPherron (2000) coefficients (see ADR-0005)."""

    def run(self, p: SimulationParameters) -> SimulationResult:
        ey = p.speed_km_s * max(-p.bz_nt, 0) / 1000
        injection = -4.4 * (ey - 0.49) if ey > 0.49 else 0.0
        decay_hours = 2.40 * math.exp(9.74 / (4.69 + ey))
        pressure = 1.6726e-6 * p.density_cm3 * p.speed_km_s**2
        offset = 7.26 * math.sqrt(pressure) - 11

        equilibrium = injection * decay_hours
        remaining = math.exp(-1 / decay_hours)
        corrected = p.initial_dst_nt - offset
        values = [p.initial_dst_nt]
        for _ in range(p.duration_hours):
            corrected = equilibrium + (corrected - equilibrium) * remaining
            values.append(round(corrected + offset, 2))
        return SimulationResult(tuple(values))
