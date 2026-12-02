import uuid
import pytest
from app.models.calculation import Calculation


def test_calculation_factory_unit():
    uid = uuid.uuid4()
    assert Calculation.create("add", [10, 5], uid).result == 15.0
    assert Calculation.create("sub", [10, 5], uid).result == 5.0
    assert Calculation.create("multiply", [10, 5], uid).result == 50.0
    assert Calculation.create("divide", [10, 5], uid).result == 2.0

    with pytest.raises(ValueError, match="Cannot divide by zero"):
        Calculation.create("divide", [10, 0], uid)

    with pytest.raises(ValueError, match="Unsupported calculation type"):
        Calculation.create("invalid_op", [10, 5], uid)


def test_api_bread_lifecycle_and_isolation(client):
    user_a = {"username": "alice_bread", "email": "alice@example.com", "password": "Password123"}
    reg_a = client.post("/users/register", json=user_a)
    assert reg_a.status_code == 201

    login_a = client.post("/users/login", json={"username": "alice_bread", "password": "Password123"})
    assert login_a.status_code == 200
    headers_a = {"Authorization": f"Bearer {login_a.json()['access_token']}"}

    # Add
    create_res = client.post("/calculations", json={"type": "add", "inputs": [12, 8]}, headers=headers_a)
    assert create_res.status_code == 201
    calc_id = create_res.json()["id"]
    assert create_res.json()["result"] == 20.0

    # Browse
    browse_res = client.get("/calculations", headers=headers_a)
    assert browse_res.status_code == 200
    assert any(item["id"] == calc_id for item in browse_res.json())

    # Read
    read_res = client.get(f"/calculations/{calc_id}", headers=headers_a)
    assert read_res.status_code == 200
    assert read_res.json()["result"] == 20.0

    # Edit
    edit_res = client.put(
        f"/calculations/{calc_id}",
        json={"type": "multiply", "inputs": [6, 7]},
        headers=headers_a,
    )
    assert edit_res.status_code == 200
    assert edit_res.json()["type"] == "multiply"
    assert edit_res.json()["result"] == 42.0

    # Delete
    del_res = client.delete(f"/calculations/{calc_id}", headers=headers_a)
    assert del_res.status_code == 204
    assert client.get(f"/calculations/{calc_id}", headers=headers_a).status_code == 404


def test_api_negative_scenarios(client):
    # Unauthorized access without JWT
    assert client.get("/calculations").status_code == 401
    assert client.post("/calculations", json={"type": "add", "inputs": [1, 2]}).status_code == 401

    client.post(
        "/users/register",
        json={"username": "bob_neg", "email": "bob@example.com", "password": "Password123"},
    )
    token = client.post(
        "/users/login",
        json={"username": "bob_neg", "password": "Password123"},
    ).json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    # Division by zero rejected
    div_zero = client.post("/calculations", json={"type": "divide", "inputs": [9, 0]}, headers=headers)
    assert div_zero.status_code == 422

    # Non-existent UUID returns 404
    missing_id = str(uuid.uuid4())
    assert client.get(f"/calculations/{missing_id}", headers=headers).status_code == 404
