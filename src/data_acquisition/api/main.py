import httpx
from fastapi import FastAPI, HTTPException

from ..application.collect_solar_wind import CollectSolarWind
from ..domain.cleaner import MeasurementCleaner
from ..domain.measurement import Measurement
from ..infrastructure.noaa_wind_client import NoaaWindClient
from ..infrastructure.noaa_wind_parser import NoaaWindParser

app = FastAPI(title="GeoStorm Data Acquisition")
collect = CollectSolarWind(NoaaWindClient(NoaaWindParser()), MeasurementCleaner())


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/solar-wind/latest")
def latest_solar_wind() -> list[Measurement]:
    try:
        return collect.run()[-10:]
    except (httpx.HTTPError, ValueError) as error:
        raise HTTPException(502, "NOAA data is unavailable") from error
