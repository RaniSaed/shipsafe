from fastapi import FastAPI

app = FastAPI(title="ShipSafe")


@app.get("/health")
def health():
    return {"status": "ok"}