import httpx

from ..domain.measurement import Measurement
from .noaa_wind_parser import NoaaWindParser

URL = "https://services.swpc.noaa.gov/json/rtsw/rtsw_wind_1m.json"


class NoaaWindClient:
    """Adapter: downloads solar wind data from NOAA."""

    def __init__(self, parser: NoaaWindParser, url: str = URL):
        self._parser = parser
        self._url = url

    def fetch(self) -> list[Measurement]:
        response = httpx.get(self._url, timeout=20)
        response.raise_for_status()
        return self._parser.parse(response.json())
