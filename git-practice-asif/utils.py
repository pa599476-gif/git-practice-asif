def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b    


from utils import add, subtract

result1 = add(10, 5)
result2 = subtract(10, 5)
result3 = divide(10, 5)

print("Addition:", result1)
print("Subtraction:", result2)
print("Division:", result3)