from fastapi.testclient import TestClient

from app import db
from app.main import app

client = TestClient(app)


def test_ready_when_db_is_up(monkeypatch):
    monkeypatch.setattr(db, "is_db_up", lambda: True)
    response = client.get("/ready")
    assert response.status_code == 200


def test_not_ready_when_db_is_down(monkeypatch):
    monkeypatch.setattr(db, "is_db_up", lambda: False)
    response = client.get("/ready")
    assert response.status_code == 503