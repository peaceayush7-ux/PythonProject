# tests/test_additional_fixtures.py
import pytest
import requests

# Test for temp_subdir fixture
def test_temp_subdir(temp_subdir):
    """Verify that temp_subdir creates a subdirectory."""
    assert temp_subdir.exists()
    # Create a test file in the subdirectory
    (temp_subdir / "test_file.txt").write_text("test")
    assert (temp_subdir / "test_file.txt").exists()

# Test for sqlite_db fixture
def test_sqlite_db(sqlite_db):
    """Verify SQLite database setup."""
    import sqlite3
    conn = sqlite3.connect(sqlite_db)
    cursor = conn.cursor()
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='users'")
    result = cursor.fetchone()
    assert result is not  None  # Ensure 'users' table exists

    cursor.execute("SELECT * FROM users")
    all_rows = cursor.fetchall()
    assert len(all_rows) == 2
    assert all_rows[0][1] == 'Alice'
    assert all_rows[1][1] == 'Bob'

    print(f"first row {all_rows[0][1]}")
    conn.close()

# Test for sample_users fixture
def test_sample_users(sample_users):
    """Verify sample_users provides correct user data."""
    assert len(sample_users) == 3
    assert sample_users[0]["name"] == "Alice"
    assert sample_users[2]["name"] == "Charlie"
    assert sample_users[0] == {"id": 1, "name": "Alice"}
    names = [user["name"] for user in sample_users]
    assert names == ["Alice", "Bob", "Charlie"]
    assert sample_users[0].get("name") == "Alice"
    assert any(user["name"] == "Alice" for user in sample_users)

# Test for run_subprocess fixture
def test_run_subprocess(run_subprocess):
    """Verify subprocess execution with output capture."""
    result = run_subprocess(["cmd", "/c", "echo", "Hello from pytest"])
    assert result.returncode == 0
    assert "Hello from pytest" in result.stdout

def fetch_data(url):
    response = requests.get(url)
    return response.json()


def test_fetch_data(mocker, global_config):
    # 1. Mock the API call
    mock_get = mocker.patch("requests.get")
    mock_get.return_value.json.return_value = {"key": "mocked_value"}
    # 2. Extract the URL from the session fixture
    url = global_config["api_url"]
    print(f"url : {url}")
    # 3. Call the function using the fixture's configuration
    result = fetch_data(url)
    print(f"result : {result}")
    # 4. Verify results
    assert result == {"key": "mocked_value"}
    mock_get.assert_called_once_with("https://api.example.com/data")
