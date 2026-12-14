def add(a, b):
    return a + b

def multiply(a, b):
    return a * b

if __name__ == "__main__":
    print("Add:", add(2, 3))
    print("Multiply:", multiply(2, 3))

def divide(a, b):
    if b == 0:
        raise ValueError("Деление на ноль невозможно")
    return a / b
