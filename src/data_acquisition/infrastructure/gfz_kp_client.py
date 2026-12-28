from datetime import datetime, timedelta, timezone

import httpx

from ..domain.kp import KpReading

URL = "https://kp.gfz.de/app/json/"


class GfzKpClient:
    """Adapter: Kp from GFZ Potsdam (parallel lists of times and values)."""

    def fetch(self) -> list[KpReading]:
        end = datetime.now(timezone.utc)
        start = end - timedelta(days=3)
        fmt = "%Y-%m-%dT%H:%M:%SZ"
        params = {"start": start.strftime(fmt), "end": end.strftime(fmt), "index": "Kp"}
        response = httpx.get(URL, params=params, timeout=20)
        response.raise_for_status()
        return self.parse(response.json())

    def parse(self, data: dict) -> list[KpReading]:
        return [
            KpReading(datetime.fromisoformat(time.replace("Z", "+00:00")), float(value), "GFZ")
            for time, value in zip(data["datetime"], data["Kp"])
            if value is not None
        ]
