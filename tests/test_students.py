from fastapi.testclient import TestClient

from config import CONNECTION_STRING
from main import app


def test_uses_test_database():
    assert CONNECTION_STRING == "dbname=sped_hub_test"


client = TestClient(app)

# test getting all students
def test_list_students():
    response = client.get("/students")
    assert response.status_code == 200
    assert len(response.json()) == 2

# test getting just one student
def test_get_student():
    response = client.get("/students/1")
    assert response.status_code == 200
    assert response.json()["first_name"] == "Jeff"

# test creating/posting a new student
def test_create_student():
    response = client.post("/students", json={"first_name": "Jeff", "last_name": "Winger", "grade_level": "12", "birth_date": "2015-03-14", "accommodations": "Extra time"})
    assert response.status_code == 201
    assert response.json()["first_name"] == "Jeff"

# test patch 
def testing_update_student():
    response = client.patch("/students/1", json={"first_name": "Jeffrey"})
    assert response.status_code == 200
    assert response.json()["first_name"] == "Jeffrey"

# test delete
def testing_delete_student():
    response = client.delete("/students/2")
    assert response.status_code == 204
    after = client.get("/students")
    assert len(after.json()) == 1

# test not my student
def test_get_student_not_mine():
    response = client.get("/students/3")
    assert response.status_code == 404