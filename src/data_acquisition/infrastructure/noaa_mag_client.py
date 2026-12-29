from datetime import datetime, timezone

import httpx

from ..domain.measurement import Measurement

URL = "https://services.swpc.noaa.gov/json/rtsw/rtsw_mag_1m.json"


class NoaaMagClient:
    """Adapter: downloads the magnetic field (Bz) from NOAA."""

    def fetch(self) -> list[Measurement]:
        response = httpx.get(URL, timeout=20)
        response.raise_for_status()
        return self.parse(response.json())

    def parse(self, rows: list[dict]) -> list[Measurement]:
        return [
            Measurement(
                time=datetime.fromisoformat(row["time_tag"].replace("Z", "")).replace(
                    tzinfo=timezone.utc),
                source=row["source"],
                speed_km_s=None,
                density_cm3=None,
                bz_nt=row.get("bz_gsm"),
            )
            for row in rows
            if row.get("active")
        ]
