from contextlib import asynccontextmanager

import httpx
from fastapi import FastAPI, HTTPException

from ..application.collect_kp import CollectKp
from ..application.collect_solar_wind import CollectSolarWind
from ..domain.cleaner import MeasurementCleaner
from ..domain.kp import KpRecord
from ..domain.kp_reconciler import KpReconciler
from ..domain.measurement import Measurement
from ..infrastructure.gfz_kp_client import GfzKpClient
from ..infrastructure.noaa_kp_client import NoaaKpClient
from ..infrastructure.noaa_wind_client import NoaaWindClient
from ..infrastructure.noaa_wind_parser import NoaaWindParser
from ..infrastructure.postgres_kp_repository import PostgresKpRepository

repository = PostgresKpRepository()


@asynccontextmanager
async def lifespan(app: FastAPI):
    repository.create_table()
    yield


app = FastAPI(title="GeoStorm Data Acquisition", lifespan=lifespan)
collect = CollectSolarWind(NoaaWindClient(NoaaWindParser()), MeasurementCleaner())
collect_kp = CollectKp([NoaaKpClient(), GfzKpClient()], KpReconciler(), repository)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/solar-wind/latest")
def latest_solar_wind() -> list[Measurement]:
    try:
        return collect.run()[-10:]
    except (httpx.HTTPError, ValueError) as error:
        raise HTTPException(502, "NOAA data is unavailable") from error


@app.post("/kp/collect")
def collect_kp_now() -> dict[str, int]:
    records = collect_kp.run()
    if not records:
        raise HTTPException(502, "No Kp provider is available")
    return {"saved": len(records)}


@app.get("/kp/latest")
def latest_kp() -> list[KpRecord]:
    return repository.latest(10)
