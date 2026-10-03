from math_utils import multiply,divide,is_even
import pytest

@pytest.mark.parametrize("a,b,result", [
    (2,3,6),
    (4,5,20),
    (10,0,0)
])
def test_multiply(a,b,result):
    assert multiply(a,b) == result

def test_divide():
    assert divide(10,2) == 5
    assert divide(5,2) == 2.5
    with pytest.raises(ValueError):
        divide(10,0)


@pytest.mark.parametrize("input_num, expected", [
    (2, True),
    (3, False),
    (0, True),
    (-1, False)
])
def test_is_even(input_num, expected):
    assert is_even(input_num) == expected