import pytest

def test_add_absence_requires_auth(client):
    response = client.post("/absences/", json={
        "student_id": "22222222-2222-2222-2222-222222222222",
        "date": "2026-02-09T08:00:00",
        "lesson": 1
    })
    assert response.status_code == 401

@pytest.mark.skip("Requires teacher token")
def test_add_absence(client, teacher_token):
    response = client.post("/absences/", json={
        "student_id": "22222222-2222-2222-2222-222222222222",
        "date": "2026-02-09T08:00:00",
        "lesson": 1,
        "justified": False
    }, headers={"Authorization": f"Bearer {teacher_token}"})
    assert response.status_code == 200
    data = response.json()
    assert data["lesson"] == 1
