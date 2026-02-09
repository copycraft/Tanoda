import pytest

def test_add_grade_requires_teacher(client):
    response = client.post("/grades/", json={
        "student_id": "22222222-2222-2222-2222-222222222222",
        "value": 5,
        "weight": 1
    })
    assert response.status_code in (401, 403)

@pytest.mark.skip("Requires teacher token")
def test_add_grade(client, teacher_token):
    response = client.post("/grades/", json={
        "student_id": "22222222-2222-2222-2222-222222222222",
        "value": 5,
        "weight": 1
    }, headers={"Authorization": f"Bearer {teacher_token}"})
    assert response.status_code == 200
    data = response.json()
    assert data["value"] == 5
