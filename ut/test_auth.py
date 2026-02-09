import pytest

def test_login_invalid_user(client):
    response = client.post("/auth/login", data={"username": "fake", "password": "fake"})
    assert response.status_code == 401
    assert response.json()["detail"] == "Invalid credentials"

def test_register_and_login(client):
    # register
    response = client.post("/auth/register", json={
        "email": "teacher@example.com",
        "password": "secret123",
        "role": "teacher",
        "school_id": "11111111-1111-1111-1111-111111111111"
    })
    assert response.status_code == 200

    # login
    response = client.post("/auth/login", data={
        "username": "teacher@example.com",
        "password": "secret123"
    })
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert data["token_type"] == "bearer"
