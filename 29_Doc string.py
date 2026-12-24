# doc_string :- it is used right after declaration of function
def fun(a,b):
    ''' in this function we calculate the sum of two numbers''' 
    return a+b
print(fun(10,20))
print(fun.__doc__) # to print that string