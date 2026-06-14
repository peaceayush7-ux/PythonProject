import pytest

@pytest.fixture
def sample_numbers():
    return (10, 5)

@pytest.fixture
def sample_list():
    data = [1,2,3]
    return data

@pytest.fixture(params=[1,2,3])
def number(request):
    return request.param

def test_add(sample_numbers):
    a, b = sample_numbers
    assert a + b == 15

def test_subtract(sample_numbers):
    a, b = sample_numbers
    assert a - b == 5

def test_length(sample_list):
    assert len(sample_list) == 3

def test_sum(sample_list):
    assert sum(sample_list) == 6

def test_square(number):
    print(f"Testing with number: {number}")
    assert number * number in (1, 4, 9)