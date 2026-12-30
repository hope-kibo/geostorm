import psycopg

from ..domain.kp import KpRecord
from . import outbox
from .outbox import add_event

CREATE = """
CREATE TABLE IF NOT EXISTS kp_records (
    time timestamptz PRIMARY KEY,
    value real NOT NULL,
    sources text[] NOT NULL,
    disagreement boolean NOT NULL
)"""

# A record seen by fewer providers never overwrites a better one.
UPSERT = """
INSERT INTO kp_records (time, value, sources, disagreement)
VALUES (%s, %s, %s, %s)
ON CONFLICT (time) DO UPDATE
SET value = excluded.value, sources = excluded.sources,
    disagreement = excluded.disagreement
WHERE cardinality(excluded.sources) >= cardinality(kp_records.sources)
  AND (kp_records.value, kp_records.sources)
      IS DISTINCT FROM (excluded.value, excluded.sources)"""

SELECT = """
SELECT time, value, sources, disagreement FROM kp_records
ORDER BY time DESC LIMIT %s"""


class PostgresKpRepository:
    """Adapter: stores Kp records. Connection settings come from PG* variables."""

    def create_table(self) -> None:
        with psycopg.connect() as connection:
            connection.execute(CREATE)
            connection.execute(outbox.CREATE)

    def save(self, records: list[KpRecord]) -> None:
        with psycopg.connect() as connection:  # one transaction: data and event
            changed = []
            for r in records:
                cursor = connection.execute(
                    UPSERT, (r.time, r.value, list(r.sources), r.disagreement))
                if cursor.rowcount:
                    changed.append({"time": r.time.isoformat(), "value": r.value})
            if changed:
                add_event(connection, "kp.updated", {"records": changed})

    def latest(self, limit: int) -> list[KpRecord]:
        with psycopg.connect() as connection:
            rows = connection.execute(SELECT, (limit,)).fetchall()
        return [KpRecord(t, round(v, 3), tuple(s), d) for t, v, s, d in reversed(rows)]
