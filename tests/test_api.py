from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_create_and_get_expense():
    payload = {
        "title": "lunch",
        "amount": 120.0,
        "category": "food",
        "spent_on": "2026-12-02",
    }
    create_res = client.post("/expenses", json=payload)
    assert create_res.status_code == 201
    created = create_res.json()
    expense_id = created["id"]
    assert created["title"] == "lunch"

    get_res = client.get(f"/expenses/{expense_id}")
    assert get_res.status_code == 200
    assert get_res.json()["amount"] == 120.0

    # Clean up test record
    delete_res = client.delete(f"/expenses/{expense_id}")
    assert delete_res.status_code == 204


def test_missing_expense_returns_404():
    response = client.get("/expenses/999999")
    assert response.status_code == 404