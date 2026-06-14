# tests/test_additional_fixtures.py
import pytest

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
    assert result is not None  # Ensure 'users' table exists
    conn.close()

# Test for sample_users fixture
def test_sample_users(sample_users):
    """Verify sample_users provides correct user data."""
    assert len(sample_users) == 3
    assert sample_users[0]["name"] == "Alice"
    assert sample_users[2]["name"] == "Charlie"

# Test for run_subprocess fixture
def test_run_subprocess(run_subprocess):
    """Verify subprocess execution with output capture."""
    result = run_subprocess(["cmd", "/c", "echo", "Hello from pytest"])
    assert result.returncode == 0
    assert "Hello from pytest" in result.stdout
