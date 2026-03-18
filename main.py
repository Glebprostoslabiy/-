def add(x, y):
    return x + y


def subtract(x, y):
    return x - y


def multiply(x, y):
    return x * y


def divide(x, y):
    if y != 0:
        return x / y
    else:
        return "Ошибка: Деление на ноль!"



def calculator(operation, x, y):
    if operation == "+":
        return add(x, y)
    elif operation == "-":
        return subtract(x, y)
    elif operation == "*":
        return multiply(x, y)
    elif operation == "/":
        return divide(x, y)
    else:
        return "Неизвестная операция!"



def test_calculator():
    assert calculator("+", 5, 3) == 8, "Тест на сложение не пройден"
    assert calculator("-", 10, 4) == 6, "Тест на вычитание не пройден"
    assert calculator("*", 2, 5) == 10, "Тест на умножение не пройден"
    assert calculator("/", 10, 2) == 5, "Тест на деление не пройден"
    assert calculator("/", 5, 0) == "Ошибка: Деление на ноль!", "Тест на деление на ноль не пройден"
    assert  calculator("+", -3, 7) == 4, "Тест на отрицательные числа не пройден"
    print("Все тесты пройдены успешно!")

test_calculator()