import asyncio
import os
from contextlib import asynccontextmanager

import httpx
from fastapi import FastAPI, HTTPException

from ..application.collect_kp import CollectKp
from ..application.collect_solar_wind import CollectSolarWind
from ..application.periodic_collector import PeriodicCollector
from ..application.solar_wind_merger import SolarWindMerger
from ..domain.cleaner import MeasurementCleaner
from ..domain.kp import KpRecord
from ..domain.kp_reconciler import KpReconciler
from ..domain.measurement import Measurement
from ..infrastructure.gfz_kp_client import GfzKpClient
from ..infrastructure.noaa_kp_client import NoaaKpClient
from ..infrastructure.noaa_mag_client import NoaaMagClient
from ..infrastructure.noaa_wind_client import NoaaWindClient
from ..infrastructure.noaa_wind_parser import NoaaWindParser
from ..infrastructure.outbox_relay import OutboxRelay
from ..infrastructure.postgres_kp_repository import PostgresKpRepository
from ..infrastructure.postgres_solar_wind_repository import PostgresSolarWindRepository

repository = PostgresKpRepository()
solar_wind = PostgresSolarWindRepository()
collect = CollectSolarWind(
    SolarWindMerger(NoaaWindClient(NoaaWindParser()), NoaaMagClient()),
    MeasurementCleaner(),
    solar_wind,
)
collect_kp = CollectKp([NoaaKpClient(), GfzKpClient()], KpReconciler(), repository)
collector = PeriodicCollector(
    [collect.run, collect_kp.run, OutboxRelay().publish_pending],
    float(os.getenv("COLLECT_INTERVAL_SECONDS", "300")),
)


@asynccontextmanager
async def lifespan(app: FastAPI):
    repository.create_table()
    solar_wind.create_table()
    task = asyncio.create_task(collector.run_forever())
    yield
    task.cancel()


app = FastAPI(title="GeoStorm Data Acquisition", lifespan=lifespan)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/solar-wind/latest")
def latest_solar_wind() -> list[Measurement]:
    return solar_wind.latest(10)


@app.post("/kp/collect")
def collect_kp_now() -> dict[str, int]:
    records = collect_kp.run()
    if not records:
        raise HTTPException(502, "No Kp provider is available")
    return {"saved": len(records)}


@app.get("/kp/latest")
def latest_kp() -> list[KpRecord]:
    return repository.latest(10)
