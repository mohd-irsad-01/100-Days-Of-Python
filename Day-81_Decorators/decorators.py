# Creating a decorator
def my_decorator(func):
    def wrapper():
        print("Before function execution")

        func()

        print("After function execution")
    return wrapper

# Applying the decorator
@my_decorator
def greet():
    print("Hello, Welcome to Pyhon")

# Calling the decorator function
greet()
