import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pytest
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_upload_with_mocking(mocker):
    """2. MOCKING TEST: Uses pytest-mock to isolate endpoint logic."""
    mocker.patch("main.parse_csv", return_value=[{"id": "99", "name": "MockUser"}])

    response = client.post("/upload", files={"file": ("test.csv", b"dummy", "text/csv")})
    
    assert response.status_code == 200
    assert response.json()["data"][0]["name"] == "MockUser"