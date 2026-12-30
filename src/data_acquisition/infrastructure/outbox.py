import uuid

import psycopg
from psycopg.types.json import Jsonb

CREATE = """
CREATE TABLE IF NOT EXISTS outbox (
    id uuid PRIMARY KEY,
    type text NOT NULL,
    payload jsonb NOT NULL,
    created_at timestamptz NOT NULL DEFAULT now(),
    published_at timestamptz
)"""


def add_event(connection: psycopg.Connection, event_type: str, payload: dict) -> None:
    """Stores an event inside the caller's transaction."""
    connection.execute(
        "INSERT INTO outbox (id, type, payload) VALUES (%s, %s, %s)",
        (uuid.uuid4(), event_type, Jsonb(payload)),
    )
