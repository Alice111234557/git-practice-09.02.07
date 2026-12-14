def add(a, b):
    return a + b

def multiply(a, b):
    return a * b

def divide(a, b):
    """Возвращает частное от деления a на b."""
    if b == 0:
        raise ValueError("Деление на ноль невозможно")
    return a / b
