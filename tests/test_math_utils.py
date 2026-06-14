from math_utils import add, subtract, is_even, find_max, sum_list, remove_duplicates

def test_add():
    assert add(2, 3) == 5

def test_subtract():
    assert subtract(5, 3) == 2

def test_is_even():   
    assert is_even(4) == True
    assert is_even(5) == False

def test_find_max():
    assert find_max(10, 20) == 20
    assert find_max(-5, -10) == -5
def test_sum_list():
    assert sum_list([1, 2, 3]) == 6
    assert sum_list([-1, -2, -3]) == -6
def test_remove_duplicates():
    assert remove_duplicates([1, 2, 2, 3]) == [1, 2, 3]
    assert remove_duplicates(['a', 'b', 'a', 'c']) == ['a', 'b', 'c']