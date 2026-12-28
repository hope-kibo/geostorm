import logging
from typing import Protocol

from ..domain.kp import KpReading, KpRecord
from ..domain.kp_reconciler import KpReconciler


class KpProvider(Protocol):
    """Port: any source of Kp readings."""

    def fetch(self) -> list[KpReading]: ...


class CollectKp:
    """Use case: ask every provider, keep working if some of them fail."""

    def __init__(self, providers: list[KpProvider], reconciler: KpReconciler):
        self._providers = providers
        self._reconciler = reconciler

    def run(self) -> list[KpRecord]:
        readings: list[KpReading] = []
        for provider in self._providers:
            try:
                readings.extend(provider.fetch())
            except Exception:
                logging.exception("Kp provider %s failed", type(provider).__name__)
        return self._reconciler.reconcile(readings)
