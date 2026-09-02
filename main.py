"""Simple calculator application with a bug to fix."""

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    # BUG: No division by zero check
    return a / b

if __name__ == "__main__":
    print(add(5, 3))
    print(divide(10, 0))  # This will crash
