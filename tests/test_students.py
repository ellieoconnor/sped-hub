
from config import CONNECTION_STRING

def test_uses_test_database():
    assert CONNECTION_STRING == "dbname=sped_hub_test"