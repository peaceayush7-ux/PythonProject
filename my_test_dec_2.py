import time
from functools import wraps
def timer_decorator(func):
    # @wraps(func)
    def wrapper(*args, **kwargs):
        start_time = time.time()       # 1. Record start time
        result = func(*args, **kwargs) # 2. Run the function
        end_time = time.time()         # 3. Record end time
        
        duration = end_time - start_time
        print(f"[Timer] Function '{func.__name__}' took {duration:.6f} seconds to run.")
        return result
    return wrapper
# Usage:
@timer_decorator
def heavy_calculation():
    # Simulate a slow calculation
    time.sleep(1.5)
    return "Done!"
heavy_calculation()

import random
from functools import wraps
def retry(func):
    # @wraps(func)
    def wrapper(*args, **kwargs):
        attempts = 3
        for attempt in range(1, attempts + 1):
            try:
                return func(*args, **kwargs)
            except Exception as e:
                print(f"Attempt {attempt} failed: {e}")
                if attempt == attempts:
                    print("Out of retry attempts. Giving up.")
                    raise e
    return wrapper
# Usage:
@retry
def fetch_api_data():
    # Simulate a flaky server that succeeds 30% of the time
    if random.random() > 0.3:
        raise ConnectionError("Server Timeout")
    return "Data fetched successfully!"
print(fetch_api_data())

import time
from functools import wraps

def throttle(seconds):
    def decorator(func):
        last_called = [0.0] # Store last call time in a mutable list
        
        @wraps(func)
        def wrapper(*args, **kwargs):
            elapsed = time.time() - last_called[0]
            if elapsed < seconds:
                wait_time = seconds - elapsed
                print(f"[Rate Limit] Please wait {wait_time:.2f} more seconds.")
                return None
            
            last_called[0] = time.time()
            return func(*args, **kwargs)
        return wrapper
    return decorator

# Usage (Limit to 1 call every 2 seconds):
@throttle(2)
def click_button():
    print("Button clicked!")

click_button() # Runs immediately
click_button() # Rate limited!
time.sleep(2)
click_button() # Runs again


