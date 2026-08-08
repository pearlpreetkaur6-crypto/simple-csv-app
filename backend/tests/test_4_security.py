import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pytest
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_security_file_type_restriction():
    """4. SECURITY TEST: Ensures non-CSV/executable files are rejected with HTTP 400."""
    bad_file = ("script.exe", b"executable code", "application/octet-stream")
    res = client.post("/upload", files={"file": bad_file})
    assert res.status_code == 400
    assert res.json()["detail"] == "Only CSV files allowed"