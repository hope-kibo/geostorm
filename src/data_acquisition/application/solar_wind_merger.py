from dataclasses import replace

from ..domain.measurement import Measurement
from .collect_solar_wind import SolarWindProvider


class SolarWindMerger:
    """Joins the plasma and magnetic field feeds by time and spacecraft."""

    def __init__(self, plasma: SolarWindProvider, magnetic: SolarWindProvider):
        self._plasma = plasma
        self._magnetic = magnetic

    def fetch(self) -> list[Measurement]:
        merged = {(m.time, m.source): m for m in self._plasma.fetch()}
        for field in self._magnetic.fetch():
            key = (field.time, field.source)
            merged[key] = replace(merged.get(key, field), bz_nt=field.bz_nt)
        return list(merged.values())
