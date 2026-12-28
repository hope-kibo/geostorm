from datetime import datetime, timezone

import httpx

from ..domain.kp import KpReading

URL = "https://services.swpc.noaa.gov/products/noaa-planetary-k-index.json"


class NoaaKpClient:
    """Adapter: Kp from NOAA (a list of objects)."""

    def fetch(self) -> list[KpReading]:
        response = httpx.get(URL, timeout=20)
        response.raise_for_status()
        return self.parse(response.json())

    def parse(self, rows: list[dict]) -> list[KpReading]:
        return [
            KpReading(
                datetime.fromisoformat(row["time_tag"]).replace(tzinfo=timezone.utc),
                float(row["Kp"]),
                "NOAA",
            )
            for row in rows
            if row.get("Kp") is not None
        ]
