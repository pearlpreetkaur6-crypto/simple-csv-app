from fastapi.testclient import TestClient
from backend.main import app

client = TestClient(app)

def test_full_upload_and_delete_flow():
    """3. INTEGRATION TEST: Tests state across Upload -> Read -> Delete endpoints."""
    # Step A: Upload CSV (including required 'email' column)
    csv_bytes = b"id,name,email\n1,Alice,alice@test.com\n2,Bob,bob@test.com"
    client.post("/upload", files={"file": ("users.csv", csv_bytes, "text/csv")})

    # Step B: Get users and verify count
    get_res = client.get("/users")
    assert len(get_res.json()) == 2

    # Step C: Delete one user and verify remaining count
    del_res = client.delete("/users/1")
    assert del_res.status_code == 200
    
    get_res_after = client.get("/users")
    assert len(get_res_after.json()) == 1
    assert get_res_after.json()[0]["name"] == "Bob"