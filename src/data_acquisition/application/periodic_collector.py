import asyncio
import logging
from collections.abc import Callable


class PeriodicCollector:
    """Runs the collection jobs again and again; one failure stops nothing."""

    def __init__(self, jobs: list[Callable[[], object]], interval_seconds: float):
        self._jobs = jobs
        self._interval = interval_seconds

    def run_once(self) -> None:
        for job in self._jobs:
            try:
                job()
            except Exception:
                logging.exception("Collection job failed")

    async def run_forever(self) -> None:
        while True:
            await asyncio.to_thread(self.run_once)
            await asyncio.sleep(self._interval)
