from datetime import datetime, timezone

from ..domain.measurement import Measurement


class NoaaWindParser:
    """Translates NOAA RTSW wind rows into domain measurements."""

    def parse(self, rows: list[dict]) -> list[Measurement]:
        return [
            Measurement(
                time=self._utc(row["time_tag"]),
                source=row["source"],
                speed_km_s=row.get("proton_speed"),
                density_cm3=row.get("proton_density"),
            )
            for row in rows
            if row.get("active")
        ]

    @staticmethod
    def _utc(text: str) -> datetime:
        moment = datetime.fromisoformat(text.replace("Z", "+00:00"))
        return moment if moment.tzinfo else moment.replace(tzinfo=timezone.utc)
