from fastapi.testclient import TestClient

from config import CONNECTION_STRING
from main import app


def test_uses_test_database():
    assert CONNECTION_STRING == "dbname=sped_hub_test"


client = TestClient(app)

def test_list_students():
    response = client.get("/students")
    assert response.status_code == 200
    assert len(response.json()) == 2