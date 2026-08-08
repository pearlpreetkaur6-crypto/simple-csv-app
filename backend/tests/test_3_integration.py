import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pytest
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_full_upload_and_delete_flow():
    """3. INTEGRATION TEST: Tests state across Upload -> Read -> Delete endpoints."""
    # Step A: Upload CSV
    csv_bytes = b"id,name\n1,Alice\n2,Bob"
    client.post("/upload", files={"file": ("users.csv", csv_bytes, "text/csv")})

    # Step B: Get users and verify count
    get_res = client.get("/users")
    assert len(get_res.json()) == 2

    # Step C: Delete user 1
    client.delete("/users/1")

    # Step D: Verify user count decreased
    get_res_after = client.get("/users")
    assert len(get_res_after.json()) == 1
    assert get_res_after.json()[0]["id"] == "2"