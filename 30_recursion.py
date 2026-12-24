# recurion :- calling the function inside itself
def factorial(x):
    if (x==0 or x==1):
        return 1
    else:
        return x * factorial(x-1)
print(factorial(5))


#fibonacchi sequence
def febonacchi(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return febonacchi(n-1) + febonacchi(n-2)
print(febonacchi(12))