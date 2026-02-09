import pytest

def test_get_users_requires_auth(client):
    response = client.get("/users/")
    assert response.status_code == 401

@pytest.mark.skip("Requires token from auth test")
def test_get_users(client, token):
    response = client.get("/users/", headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 200
    assert isinstance(response.json(), list)
