# local variable
def new():
    num1 = 10
    num2 = 20
print(num1) # error

def sum():
    global num1,num2
    num1 = 10
    num2 = 20
print(num1) #no error