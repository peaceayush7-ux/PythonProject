def my_decorator(func):
    def wrapper():
        print("Something is happening before the function is called.")
        func()  # Call the original function
        print("Something is happening after the function is called.")
    return wrapper

@my_decorator
def say_hello():
    print("Hello!")
# Calling the decorated function
say_hello()


def print_args_decorator(func):
    def wrapper(*args, **kwargs):
        print(f"Calling {func.__name__} with args: {args} and kwargs: {kwargs}")
        return func(*args, **kwargs)
    return wrapper

@print_args_decorator
def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"

print(greet("Alice", greeting="Welcome"))

@print_args_decorator
def test(number, is_odd="False",is_even = "True"):
    print("Test function")
test(1, is_odd ='False', is_even = 'True')

# Example 1: *args and **kwargs

def demo(*args, **kwargs):
    print("args:", args)
    print("kwargs:", kwargs)

demo(10, 20, 30, name="Alice", city="Paris")

# Example 2: *numbers

def add_all(*numbers):
    return sum(numbers)

print(add_all(1, 2, 3, 4))

