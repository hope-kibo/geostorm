from fastapi import FastAPI

app = FastAPI(title="GeoStorm Data Acquisition")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}
