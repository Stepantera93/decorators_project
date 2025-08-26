def catch_errors(func):
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except Exception as e:
            print(f"Found 1 error during execution of your function: {type(e).__name__} {e}")
    return wrapper


@catch_errors
def risky_function(data):
    print(data["key"])  

    
#тест з помилкою: key не існує — має вивести повідомлення про помилку
risky_function({"foo": "bar"})

#тест без помилки: key існуе — має вивести "bar"
risky_function({"key": "bar"})