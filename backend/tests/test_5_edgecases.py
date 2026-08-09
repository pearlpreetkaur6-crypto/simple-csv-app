import pytest
from fastapi.testclient import TestClient
from backend.main import app

client = TestClient(app)

def test_upload_empty_csv():
    """Edge Case: Uploading a 0-byte empty file should fail with 400 Bad Request."""
    files = {"file": ("empty.csv", b"", "text/csv")}
    response = client.post("/upload", files=files)
    assert response.status_code == 400
    assert "empty" in response.json()["detail"].lower()

def test_upload_malformed_csv():
    """Edge Case: Uploading non-UTF8 binary data should fail with 400 Bad Request."""
    bad_binary_data = b"\x80\x81\x82\x83"
    files = {"file": ("malformed.csv", bad_binary_data, "text/csv")}
    response = client.post("/upload", files=files)
    assert response.status_code == 400

def test_delete_non_existent_user():
    """Edge Case: Deleting a user ID that does not exist should return 404 Not Found."""
    response = client.delete("/users/non_existent_9999")
    assert response.status_code == 404
    assert "does not exist" in response.json()["detail"]