def cube(i):
    return i*i*i
l = [1, 2, 3, 4, 5, 6]
newl = []
for i in l:
    newl.append(cube(i))
print(newl)

#MAP
newl = list(map(cube,l)) # can be used for multyple data type
print(newl)


# FILLTER 
def filter_fun(a):
    return a>2
newl = list(filter(filter_fun, l))  # used to selecte specific character and removes unwanted character
print(newl)


# REDUCE
from functools import reduce

num = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

def sum(x, y):
    return x+y

sum = reduce(sum, num)
print(sum)