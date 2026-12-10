from fastapi.testclient import TestClient
import pytest

import app.main as main_module
import app.database.database as database_module
from app.main import app

client = TestClient(app)


@pytest.fixture(autouse=True)
def reset_app_state(monkeypatch, tmp_path):
    test_database = tmp_path / "test_payments.db"

    monkeypatch.setattr(
        database_module,
        "DATABASE_PATH",
        test_database,
    )

    database_module.initialize_database()

    main_module.daily_spending = 0

    yield

    main_module.daily_spending = 0


def test_root_and_health():
    root_res = client.get("/")
    assert root_res.status_code == 200
    assert root_res.json()["status"] == "running"

    health_res = client.get("/health")
    assert health_res.status_code == 200
    assert health_res.json() == {"status": "healthy"}


def test_create_payment_approved_and_retrieves_it(monkeypatch):
    seen_calls = []

    def fake_check_payment(merchant, amount, spent):
        seen_calls.append((merchant, amount, spent))
        return "APPROVED"

    monkeypatch.setattr(main_module, "check_payment", fake_check_payment)

    res = client.post("/payments", json={"merchant": "  Acme Cloud  ", "amount": 25.5})
    assert res.status_code == 200
    data = res.json()
    payment_id = data["id"]

    assert isinstance(payment_id, int)
    assert data["merchant"] == "Acme Cloud"
    assert data["amount"] == 25.5
    assert data["decision"] == "APPROVED"
    assert "created_at" in data
    assert main_module.daily_spending == 25.5
    assert seen_calls == [("Acme Cloud", 25.5, 0)]

    get_res = client.get(f"/payments/{payment_id}")
    assert get_res.status_code == 200
    assert get_res.json() == data

    list_res = client.get("/payments")
    assert list_res.status_code == 200
    assert any(item["id"] == payment_id for item in list_res.json())


def test_create_payment_unauthorized_merchant_returns_400(monkeypatch):
    monkeypatch.setattr(
        main_module,
        "check_payment",
        lambda merchant, amount, spent: "REJECTED: Unauthorized merchant",
    )

    before_count = len(client.get("/payments").json())
    res = client.post("/payments", json={"merchant": "Blocked Corp", "amount": 50.0})
    assert res.status_code == 400
    assert res.json() == {"detail": "REJECTED: Unauthorized merchant"}
    assert main_module.daily_spending == 0
    assert len(client.get("/payments").json()) == before_count


def test_create_payment_validation_errors():
    whitespace_merchant = client.post("/payments", json={"merchant": "   ", "amount": 10.0})
    assert whitespace_merchant.status_code == 422

    zero_amount = client.post("/payments", json={"merchant": "Acme Cloud", "amount": 0})
    assert zero_amount.status_code == 422

    negative_amount = client.post("/payments", json={"merchant": "Acme Cloud", "amount": -5.0})
    assert negative_amount.status_code == 422


def test_get_and_delete_missing_payment_returns_404():
    assert client.get("/payments/999999").status_code == 404
    assert client.delete("/payments/999999").status_code == 404


def test_delete_existing_payment(monkeypatch):
    monkeypatch.setattr(main_module, "check_payment", lambda merchant, amount, spent: "APPROVED")
    create_res = client.post("/payments", json={"merchant": "Acme Cloud", "amount": 15.0})
    assert create_res.status_code == 200
    payment_id = create_res.json()["id"]

    del_res = client.delete(f"/payments/{payment_id}")
    assert del_res.status_code == 200
    assert del_res.json()["message"] == "Payment deleted successfully"
    assert client.get(f"/payments/{payment_id}").status_code == 404

    list_res = client.get("/payments")
    assert list_res.status_code == 200
    assert all(item["id"] != payment_id for item in list_res.json())


def test_update_existing_payment_returns_403(monkeypatch):
    monkeypatch.setattr(
        main_module,
        "check_payment",
        lambda merchant, amount, spent: "APPROVED",
    )

    create_res = client.post(
        "/payments",
        json={"merchant": "Acme Cloud", "amount": 25.0},
    )

    assert create_res.status_code == 200

    payment_id = create_res.json()["id"]

    update_res = client.put(
        f"/payments/{payment_id}",
        json={"merchant": "Amazon", "amount": 50.0},
    )

    assert update_res.status_code == 403
    assert update_res.json() == {
        "detail": "Payment records cannot be modified"
    }

def test_update_missing_payment_returns_404():
    update_res = client.put(
        "/payments/999999",
        json={"merchant": "Amazon", "amount": 50.0},
    )

    assert update_res.status_code == 404
    assert update_res.json() == {
        "detail": "Payment not found"
    }

def test_repeated_delete_returns_404(monkeypatch):
    monkeypatch.setattr(
        main_module,
        "check_payment",
        lambda merchant, amount, spent: "APPROVED",
    )

    create_res = client.post(
        "/payments",
        json={"merchant": "Acme Cloud", "amount": 20.0},
    )

    assert create_res.status_code == 200

    payment_id = create_res.json()["id"]

    first_delete = client.delete(f"/payments/{payment_id}")
    assert first_delete.status_code == 200

    second_delete = client.delete(f"/payments/{payment_id}")
    assert second_delete.status_code == 404
    assert second_delete.json() == {
        "detail": "Payment not found"

    }
