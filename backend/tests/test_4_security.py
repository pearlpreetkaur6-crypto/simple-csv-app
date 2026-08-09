from fastapi.testclient import TestClient
from backend.main import app

client = TestClient(app)

def test_security_file_type_restriction():
    """4. SECURITY TEST: Ensures non-CSV/executable files are rejected with HTTP 400."""
    bad_file = ("script.exe", b"executable code", "application/octet-stream")
    res = client.post("/upload", files={"file": bad_file})
    
    assert res.status_code == 400
    assert "Invalid file extension" in res.json()["detail"]