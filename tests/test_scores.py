from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


# a valid score still gets created
def test_create_score():
    response = client.post("/goals/1/scores", json={"value": 7})
    assert response.status_code == 201
    assert response.json()["value"] == 7


# no value and no notes -> CheckViolation -> 400
def test_create_score_empty():
    response = client.post("/goals/1/scores", json={})
    assert response.status_code == 400
    assert response.json()["detail"] == "Either value or notes is required"


# the 404 for a goal I don't own still comes through the try/except
def test_create_score_goal_not_mine():
    response = client.post("/goals/3/scores", json={"value": 7})
    assert response.status_code == 404
