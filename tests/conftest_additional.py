# tests/conftest_additional.py
import pytest
from pathlib import Path

@pytest.fixture
def temp_subdir(tmp_path):
    """Create a subdirectory inside the temporary directory."""
    subdir = tmp_path / "subdir"
    subdir.mkdir()
    yield subdir
    # optionally clean up, but tmp_path will be removed automatically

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
    # The file will be removed when the temporary directory is cleaned up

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