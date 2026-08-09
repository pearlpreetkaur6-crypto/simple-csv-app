from fastapi.testclient import TestClient
from backend.main import app

client = TestClient(app)

def test_unit_parse_csv_valid_data():
    """Unit test for verifying CSV parsing via upload endpoint."""
    csv_content = b"id,name,email,role\n1,Alice,alice@example.com,Admin"
    files = {"file": ("test.csv", csv_content, "text/csv")}
    
    response = client.post("/upload", files=files)
    
    assert response.status_code == 200
    data = response.json()
    assert len(data["users"]) == 1
    assert data["users"][0]["name"] == "Alice"
    assert data["users"][0]["email"] == "alice@example.com"