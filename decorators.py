def my_decorator(func):

    def wrapper():
        print("Before function execution")

        func()

        print("After function execution")

    return wrapper


@my_decorator
def greet():
    print("Hello, welcome to Python decorators!")


greet()


import time

def timer(func):
    def wrapper():
        start = time.time()
        func()
        end = time.time()

        print("Execution time:", end - start)

    return wrapper

@timer
def display():
    time.sleep(2)
    print("Hello")

display()