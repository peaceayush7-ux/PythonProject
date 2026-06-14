def add(a, b):
    return a + b

def subtract(a, b):
    return a - b
def is_even(n):
    return n % 2 == 0
def find_max(a, b):
    return max(a, b)
def sum_list(numbers):
    return sum(numbers)
def remove_duplicates(data):
    """Removes duplicates from a list while preserving order."""
    return list(dict.fromkeys(data))
def multiply(a, b):
    return a * b

def divide(a,b):  
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b