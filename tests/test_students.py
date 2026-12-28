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

# PATCH sending null clears a nullable field (Jeff's next_iep_date is 2026-12-11 in seed.sql)
def test_update_student_clears_date():
    response = client.patch("/students/1", json={"next_iep_date": None})
    assert response.status_code == 200
    assert response.json()["next_iep_date"] is None

# PATCH changes only the fields that were sent; the rest keep their seed values
def test_update_student_only_sent_fields():
    response = client.patch("/students/1", json={"grade_level": "10th"})
    assert response.status_code == 200
    student = response.json()
    assert student["grade_level"] == "10th"
    assert student["first_name"] == "Jeff"
    assert student["next_iep_date"] == "2026-12-11"

# PATCH with an empty body is the client's mistake: 400, not 500
def test_update_student_empty_body():
    response = client.patch("/students/1", json={})
    assert response.status_code == 400
    assert response.json()["detail"] == "No fields to update"

# PATCH null on a NOT NULL column: 400, and the student is unchanged
def test_update_student_required_field_null():
    response = client.patch("/students/1", json={"first_name": None})
    assert response.status_code == 400
    assert response.json()["detail"] == "Required field cannot be empty"
    assert client.get("/students/1").json()["first_name"] == "Jeff"

# PATCH someone else's student (Annie, teacher 3): 404
def test_update_student_not_mine():
    response = client.patch("/students/3", json={"grade_level": "10th"})
    assert response.status_code == 404