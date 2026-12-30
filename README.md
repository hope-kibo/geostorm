# GeoStorm

**EN:** Platform for Monitoring, Analysis and Simulation of Geomagnetic Activity  
**RO:** Platformă pentru monitorizarea, analiza și simularea activității geomagnetice

Seminar project, Software Systems Architecture, 2026–2027.

## Problem

Solar activity can disturb Earth's magnetic field and affect GPS, radio
communications, satellites and power grids. Public data about it is spread
across several providers and formats. GeoStorm collects and cleans this data,
analyses it, simulates hypothetical storms and sends alerts.

## Architecture

Event-driven microservices with a hexagonal structure inside each service.
See [docs/adr](docs/adr) and [docs/diagrams](docs/diagrams).

| Service | Responsibility | State |
|---|---|---|
| Data Acquisition | collects, cleans, merges and stores data | working |
| Simulation | runs storm scenarios in the background | planned |
| Analysis | computes indicators and detects intense activity | planned |
| Notification | sends Telegram alerts | planned |

## Run

Requires Docker.

1. Copy `.env.example` to `.env` and set the passwords.
2. Run `docker compose up --build`.
3. Open http://localhost:8001/docs.

## Test

Requires Python 3.12.

```
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\Activate.ps1
pip install -r requirements-dev.txt -r src/data_acquisition/requirements.txt
pytest
```
