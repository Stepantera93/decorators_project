import time
from functools import wraps

def rate_limiter(calls_per_minute):
    def decorator(func):
        call_times = []

        @wraps(func)
        def wrapper(*args, **kwargs):
            nonlocal call_times
            current_time = time.time()

            # Очистити старі виклики старше 60 секунд
            call_times = [t for t in call_times if current_time - t < 60]

            if len(call_times) >= calls_per_minute:
                raise Exception("Rate limit exceeded")

            call_times.append(current_time)
            return func(*args, **kwargs)

        return wrapper
    return decorator


@rate_limiter(calls_per_minute=2)
def greet(name):
    print(f"Hello, {name}!")



#тест перший — перший виклик, має вивести Hello, Anastasiia!
greet("Anastasiia")

#тест два — другий виклик, має вивести Hello, Steve!
greet("Steve")

#тест три — третій виклик підряд, перевищує ліміт → має викинути помилку
greet("Frank")