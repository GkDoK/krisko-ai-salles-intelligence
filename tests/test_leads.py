import os
import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_invalid_lead():
    assert client.post("/leads", json={"company": " ", "industry": "Retail"}).status_code == 422

@pytest.mark.skipif(os.getenv("RUN_DB_TESTS") != "1", reason="requires migrated PostgreSQL")
def test_lead_lifecycle():
    from app.db import SessionLocal
    from app.models import Lead
    from uuid import UUID
    response = client.post("/leads", json={"company": "Synthetic Store", "industry": "Retail"})
    assert response.status_code == 201
    lead_id = response.json()["id"]
    try:
        assert client.get(f"/leads/{lead_id}").json()["company"] == "Synthetic Store"
        assert any(row["id"] == lead_id for row in client.get("/leads").json())
    finally:
        with SessionLocal() as db:
            db.delete(db.get(Lead, UUID(lead_id)))
            db.commit()
    assert client.get(f"/leads/{lead_id}").status_code == 404
