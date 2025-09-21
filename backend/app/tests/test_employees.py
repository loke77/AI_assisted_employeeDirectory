from fastapi.testclient import TestClient
from ..main import app

client = TestClient(app)

def test_create_employee():
    """Test scaffolded by AI"""
    response = client.post("/employees/", json={"name": "Alice", "role": "Engineer"})
    assert response.status_code == 200
    assert response.json()["name"] == "Alice"
