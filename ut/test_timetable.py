import pytest

def test_create_timetable(client):
    response = client.post("/timetable/", json={
        "class_id": "33333333-3333-3333-3333-333333333333",
        "teacher_id": "11111111-1111-1111-1111-111111111111",
        "day": "Monday",
        "lesson_number": 1,
        "subject": "Math"
    })
    assert response.status_code == 200
    data = response.json()
    assert data["subject"] == "Math"

def test_teacher_add_grade_only_for_own_lesson(client, teacher_token):
    # teacher tries to add a grade to a lesson they don't teach
    response = client.post("/grades/", json={
        "student_id": "22222222-2222-2222-2222-222222222222",
        "value": 4,
        "weight": 1,
        "lesson_id": "44444444-4444-4444-4444-444444444444"
    }, headers={"Authorization": f"Bearer {teacher_token}"})
    assert response.status_code == 403  # forbidden
