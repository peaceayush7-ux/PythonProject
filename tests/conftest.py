import pytest
from pathlib import Path

# Fixtures from conftest_additional.py
@pytest.fixture
def temp_subdir(tmp_path):
    """Create a subdirectory inside the temporary directory."""
    subdir = tmp_path / "subdir"
    subdir.mkdir()
    yield subdir

@pytest.fixture
def sqlite_db(tmp_path):
    """Create a temporary SQLite database file and return its path."""
    db_file = tmp_path / "test.db"
    import sqlite3
    conn = sqlite3.connect(db_file)
    conn.execute("CREATE TABLE users (id INTEGER PRIMARY KEY, name TEXT)")
    conn.commit()
    conn.close()
    yield db_file

@pytest.fixture
def sample_users():
    """Provide a sample list of user dictionaries."""
    return [
        {"id": 1, "name": "Alice"},
        {"id": 2, "name": "Bob"},
        {"id": 3, "name": "Charlie"},
    ]

@pytest.fixture
def run_subprocess():
    """Return a helper that runs a subprocess and captures output."""
    import subprocess
    def _run(cmd, **kwargs):
        result = subprocess.run(cmd, capture_output=True, text=True, **kwargs)
        return result
    return _run


@pytest.fixture
def demo_numbers():
    """A simple shared fixture for examples and quick tests."""
    return (4, 6)


@pytest.fixture
def demo_user():
    """Another shared fixture showing reusable test data."""
    return {"name": "Alex", "role": "student"}


@pytest.fixture
def temp_example_file(tmp_path):
    """Fixture with setup and teardown using tmp_path."""
    file_path = tmp_path / "example.txt"
    file_path.write_text("hello from pytest")
    yield file_path
    # Teardown happens after the test finishes.
