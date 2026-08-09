from fastapi.testclient import TestClient
from backend.main import app

client = TestClient(app)

def test_upload_with_mocking(mocker):
    """2. MOCKING TEST: Uses pytest-mock to mock DictReader inside backend.main."""
    # Define what the CSV reader should yield when called
    mock_users_data = [
        {"id": "99", "name": "MockUser", "email": "mock@test.com", "role": "Tester"}
    ]

    # Create a mock DictReader that has a .fieldnames property and yields our list
    mock_reader = mocker.MagicMock()
    mock_reader.fieldnames = ["id", "name", "email", "role"]
    mock_reader.__iter__.return_value = iter(mock_users_data)

    # Patch csv.DictReader inside backend.main
    mocker.patch("backend.main.csv.DictReader", return_value=mock_reader)

    # Send file request
    files = {"file": ("mocked.csv", b"id,name,email\n1,a,b", "text/csv")}
    response = client.post("/upload", files=files)

    assert response.status_code == 200
    data = response.json()
    assert len(data["users"]) == 1
    assert data["users"][0]["name"] == "MockUser"
    assert data["users"][0]["email"] == "mock@test.com"