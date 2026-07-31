from fastapi.testclient import TestClient

from src.main import app, expenses


client = TestClient(app)


def setup_function():
    """Clear in-memory expenses before each test."""
    expenses.clear()


def test_add_expense():
    response = client.post(
        "/expenses",
        json={
            "id": 1,
            "title": "Lunch",
            "amount": 250.50,
            "category": "Food",
            "date": "2026-07-31",
        },
    )

    assert response.status_code == 201

    data = response.json()

    assert data["id"] == 1
    assert data["title"] == "Lunch"
    assert data["amount"] == "250.5"
    assert data["category"] == "Food"


def test_get_all_expenses():
    client.post(
        "/expenses",
        json={
            "id": 1,
            "title": "Lunch",
            "amount": 250,
            "category": "Food",
            "date": "2026-07-31",
        },
    )

    client.post(
        "/expenses",
        json={
            "id": 2,
            "title": "Bus Ticket",
            "amount": 50,
            "category": "Transport",
            "date": "2026-07-31",
        },
    )

    response = client.get("/expenses")

    assert response.status_code == 200
    assert len(response.json()) == 2


def test_filter_expenses_by_category():
    client.post(
        "/expenses",
        json={
            "id": 1,
            "title": "Lunch",
            "amount": 250,
            "category": "Food",
            "date": "2026-07-31",
        },
    )

    client.post(
        "/expenses",
        json={
            "id": 2,
            "title": "Bus Ticket",
            "amount": 50,
            "category": "Transport",
            "date": "2026-07-31",
        },
    )

    response = client.get("/expenses?category=Food")

    assert response.status_code == 200

    data = response.json()

    assert len(data) == 1
    assert data[0]["category"] == "Food"


def test_total_expenses():
    client.post(
        "/expenses",
        json={
            "id": 1,
            "title": "Lunch",
            "amount": 250.50,
            "category": "Food",
            "date": "2026-07-31",
        },
    )

    client.post(
        "/expenses",
        json={
            "id": 2,
            "title": "Bus Ticket",
            "amount": 50,
            "category": "Transport",
            "date": "2026-07-31",
        },
    )

    response = client.get("/expenses/total")

    assert response.status_code == 200
    assert response.json()["total"] == 300.5


def test_total_expenses_by_category():
    client.post(
        "/expenses",
        json={
            "id": 1,
            "title": "Lunch",
            "amount": 250,
            "category": "Food",
            "date": "2026-07-31",
        },
    )

    client.post(
        "/expenses",
        json={
            "id": 2,
            "title": "Dinner",
            "amount": 400,
            "category": "Food",
            "date": "2026-07-31",
        },
    )

    client.post(
        "/expenses",
        json={
            "id": 3,
            "title": "Bus Ticket",
            "amount": 50,
            "category": "Transport",
            "date": "2026-07-31",
        },
    )

    response = client.get("/expenses/total?category=Food")

    assert response.status_code == 200
    assert response.json()["total"] == 650


def test_delete_expense():
    client.post(
        "/expenses",
        json={
            "id": 1,
            "title": "Lunch",
            "amount": 250,
            "category": "Food",
            "date": "2026-07-31",
        },
    )

    response = client.delete("/expenses/1")

    assert response.status_code == 200
    assert response.json()["id"] == 1

    get_response = client.get("/expenses")

    assert get_response.json() == []


def test_delete_nonexistent_expense():
    response = client.delete("/expenses/999")

    assert response.status_code == 404


def test_duplicate_expense_id():
    expense = {
        "id": 1,
        "title": "Lunch",
        "amount": 250,
        "category": "Food",
        "date": "2026-07-31",
    }

    first_response = client.post("/expenses", json=expense)
    second_response = client.post("/expenses", json=expense)

    assert first_response.status_code == 201
    assert second_response.status_code == 409


def test_invalid_expense_amount():
    response = client.post(
        "/expenses",
        json={
            "id": 1,
            "title": "Invalid Expense",
            "amount": -100,
            "category": "Food",
            "date": "2026-07-31",
        },
    )

    assert response.status_code == 422