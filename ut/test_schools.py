import pytest

def test_create_school(client):
    response = client.post("/schools/", json={
        "name": "Test School",
        "code": "TS001",
        "active": True
    })
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Test School"
    assert data["code"] == "TS001"

def test_get_schools(client):
    response = client.get("/schools/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)
