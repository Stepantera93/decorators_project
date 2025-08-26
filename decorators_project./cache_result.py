def cache_result(func):
    cache = {}

    def wrapper(*args, **kwargs):
        key = (args, tuple(sorted(kwargs.items())))
        if key in cache:
            print("Returning cached result")
            return cache[key]
        result = func(*args, **kwargs)
        cache[key] = result
        return result

    return wrapper


@cache_result
def multiply(a, b):
    print(f"Calculating {a} * {b}")
    return a * b



#тут перший тест — функція виконується і обчислює результат
print(multiply(2, 3))  # має вивести "Calculating 2 * 3", потім 6

#тест другий — ті самі аргументи, тому результат береться з кешу
print(multiply(2, 3))  #має вивести "Returning cached result", потім 6 