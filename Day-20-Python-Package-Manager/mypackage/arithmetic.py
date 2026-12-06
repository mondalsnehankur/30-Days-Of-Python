def add_numbers(*args):
    return sum(args)

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def division(a, b):
    if b == 0:
        raise ZeroDivisionError("division by zero is not allowed")
    return a / b

def remainder(a, b):
    if b == 0:
        raise ZeroDivisionError("remainder by zero is not allowed")
    return a % b

def power(a, b):
    return a ** b
