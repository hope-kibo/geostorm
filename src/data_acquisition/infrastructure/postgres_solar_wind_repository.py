import psycopg

from ..domain.measurement import Measurement

CREATE = """
CREATE TABLE IF NOT EXISTS solar_wind (
    time timestamptz,
    source text,
    speed_km_s real,
    density_cm3 real,
    bz_nt real,
    PRIMARY KEY (time, source)
)"""

# A missing value never erases a stored one.
UPSERT = """
INSERT INTO solar_wind VALUES (%s, %s, %s, %s, %s)
ON CONFLICT (time, source) DO UPDATE SET
    speed_km_s = COALESCE(excluded.speed_km_s, solar_wind.speed_km_s),
    density_cm3 = COALESCE(excluded.density_cm3, solar_wind.density_cm3),
    bz_nt = COALESCE(excluded.bz_nt, solar_wind.bz_nt)"""

SELECT = "SELECT * FROM solar_wind ORDER BY time DESC LIMIT %s"


class PostgresSolarWindRepository:
    """Adapter: stores solar wind measurements in PostgreSQL."""

    def create_table(self) -> None:
        with psycopg.connect() as connection:
            connection.execute(CREATE)

    def save(self, items: list[Measurement]) -> None:
        rows = [(m.time, m.source, m.speed_km_s, m.density_cm3, m.bz_nt) for m in items]
        with psycopg.connect() as connection:
            connection.cursor().executemany(UPSERT, rows)

    def latest(self, limit: int) -> list[Measurement]:
        with psycopg.connect() as connection:
            rows = connection.execute(SELECT, (limit,)).fetchall()
        return [Measurement(*row) for row in reversed(rows)]
