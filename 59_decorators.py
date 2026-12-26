def decorator(fnx):
    def wrapper():
        print("before function")
        fnx()
        print('after function')
    return wrapper
@decorator
def greet():
    print("hello world")

greet()