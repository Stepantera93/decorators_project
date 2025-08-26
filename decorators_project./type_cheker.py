from functools import wraps
from inspect import signature

def check_types(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        sig = signature(func)
        bound = sig.bind(*args, **kwargs)
        bound.apply_defaults()

        for name, value in bound.arguments.items():
            expected = func.__annotations__.get(name)
            if expected and not isinstance(value, expected):
                raise TypeError(f"Argument '{name}' must be {expected.__name__}, not {type(value).__name__}")

        result = func(*args, **kwargs)

        expected_return = func.__annotations__.get("return")
        if expected_return and not isinstance(result, expected_return):
            raise TypeError(f"Return value must be {expected_return.__name__}, not {type(result).__name__}")

        return result
    return wrapper

@check_types
def add(a: int, b: int) -> int:
    return a + b

#тест правильний — обидва значення типу int, результат int
print(add(2, 3))  #має вивести 5

#тест з помилкою — значення типу str, має викинути TypeError
print(add("1", "2"))