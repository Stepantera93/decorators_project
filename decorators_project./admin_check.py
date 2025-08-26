def is_admin(func):
    def wrapper(*args, **kwargs):
        user_type = kwargs.get("user_type")
        if user_type != "admin":
            raise ValueError("Permission denied")
        return func(*args, **kwargs)
    return wrapper

@is_admin
def show_customer_receipt(*args, **kwargs):
    print("Function passed as it should be")

    #тест з user — не має пройти, очікуємо помилку
try:
    show_customer_receipt(user_type="user")
except Exception as e:
    print(e)

# тест з admin — має пройти успішно
show_customer_receipt(user_type="admin")