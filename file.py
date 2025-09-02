import json
import random
import time
from functools import wraps

users = []
current_user_name = None

def logging_before(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"CALLING {func.__name__}: ARGS={args}, KWARGS={kwargs}")
        return func(*args, **kwargs)
    return wrapper

def logging_after(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        print(f"PROCESSED {func.__name__}: RESULT={result}")
        return result
    return wrapper

def timer(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()
        print(f"TIMER LOG: {func.__name__} took {end_time - start_time} seconds")
        return result
    return wrapper

def access_required(required_role):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            global current_user_name
            if current_user_name is None:
                current_user_name = input("Enter your name: ")
            
            user = next((u for u in users if u['name'] == current_user_name), None)
            if user is None:
                raise PermissionError("Користувача не знайдено")
            
            if user['access_right'] != required_role:
                raise PermissionError("Недостатньо прав доступу")
            
            return func(*args, **kwargs)
        return wrapper
    return decorator

def sort_result(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        return sorted(result)
    return wrapper

@sort_result
@access_required('admin')
@timer
@logging_before
@logging_after
def get_shuffled_alphabet():
    alphabet = list('abcdefghijklmnopqrstuvwxyz')
    random.shuffle(alphabet)
    return alphabet

if __name__ == "__main__":
    try:
        with open('data.json', 'r') as f:
            users = json.load(f)
    except FileNotFoundError:
        print("Файл data.json не знайдено")
        exit(1)
    try:
        result = get_shuffled_alphabet()
        print("Результат:", result)
    except PermissionError as e:
        print("Помилка доступу:", e)