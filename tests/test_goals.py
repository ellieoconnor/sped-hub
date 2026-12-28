from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


# a valid goal still gets created (the try/except didn't break the happy path)
def test_create_goal():
    response = client.post("/students/1/goals", json={"category_id": 1, "goal_text": "Reads 3 passages", "target_value": 80, "due_date": "2027-06-01"})
    assert response.status_code == 201
    assert response.json()["goal_text"] == "Reads 3 passages"


# POST: category 999 doesn't exist -> ForeignKeyViolation -> 400
def test_create_goal_bad_category():
    response = client.post("/students/1/goals", json={"category_id": 999, "goal_text": "Bad category", "target_value": 80, "due_date": "2027-06-01"})
    assert response.status_code == 400
    assert response.json()["detail"] == "Category 999 does not exist"


# POST: no target_value and no target_notes -> CheckViolation -> 400
def test_create_goal_no_target():
    response = client.post("/students/1/goals", json={"category_id": 1, "goal_text": "No target", "due_date": "2027-06-01"})
    assert response.status_code == 400
    assert response.json()["detail"] == "Either target_value or target_notes is required"


# POST: the 404 for a student I don't own still comes through the try/except
def test_create_goal_student_not_mine():
    response = client.post("/students/3/goals", json={"category_id": 1, "goal_text": "Annie goal", "target_value": 80, "due_date": "2027-06-01"})
    assert response.status_code == 404


# PATCH: category 999 -> 400
def test_update_goal_bad_category():
    response = client.patch("/goals/1", json={"category_id": 999})
    assert response.status_code == 400
    assert response.json()["detail"] == "Category 999 does not exist"


# PATCH: a valid category change still works
def test_update_goal_category():
    response = client.patch("/goals/1", json={"category_id": 2})
    assert response.status_code == 200
    assert response.json()["category_id"] == 2
