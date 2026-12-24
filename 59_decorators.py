def decorate(function):
    def wrapper(*args,**kwargs):
        print("adding decorations")
        function(*args,**kwargs)
        print("gift is ready")
    return wrapper

@decorate
def making_gift(): # 1
    print("gift is being prepare")

decorate(making_gift()) # 2

def plus(a,b):
    print(a+b)

decorate(plus)(1,2)

