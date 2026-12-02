from fastapi import FastAPI, Response

from app import db

app = FastAPI(title="ShipSafe")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/ready")
def ready(response: Response):
    if not db.is_db_up():
        response.status_code = 503
        return {"status": "unavailable"}
    return {"status": "ready"}