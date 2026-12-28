import psycopg

from ..domain.kp import KpRecord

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
WHERE cardinality(excluded.sources) >= cardinality(kp_records.sources)"""

SELECT = """
SELECT time, value, sources, disagreement FROM kp_records
ORDER BY time DESC LIMIT %s"""


class PostgresKpRepository:
    """Adapter: stores Kp records. Connection settings come from PG* variables."""

    def create_table(self) -> None:
        with psycopg.connect() as connection:
            connection.execute(CREATE)

    def save(self, records: list[KpRecord]) -> None:
        with psycopg.connect() as connection:
            for r in records:
                connection.execute(UPSERT, (r.time, r.value, list(r.sources), r.disagreement))

    def latest(self, limit: int) -> list[KpRecord]:
        with psycopg.connect() as connection:
            rows = connection.execute(SELECT, (limit,)).fetchall()
        return [KpRecord(t, round(v, 3), tuple(s), d) for t, v, s, d in reversed(rows)]
