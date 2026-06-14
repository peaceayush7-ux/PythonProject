from math_utils import add, subtract


def test_shared_fixture_numbers(demo_numbers):
    a, b = demo_numbers
    assert add(a, b) == 10
    assert subtract(b, a) == 2


def test_shared_fixture_user(demo_user):
    assert demo_user["name"] == "Alex"
    assert demo_user["role"] == "student"


def test_tmp_path_fixture(temp_example_file):
    assert temp_example_file.exists()
    assert temp_example_file.read_text() == "hello from pytest"
