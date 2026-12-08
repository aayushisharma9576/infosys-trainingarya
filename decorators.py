#create a decorator functions that logs when say hello () is called
def my_decorator(func):
    def wrapper():
        print("before the fucntion is called")
        func()
        print("after the function is called")
    return wrapper

@my_decorator
def say_hello():
    print("hello")
    
say_hello()   