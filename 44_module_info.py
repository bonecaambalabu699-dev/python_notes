'''
packages are installed to access there module
if we install any package it will also install there dependent module
'''
import math # to import whole function of mudule
result = math.sqrt(9)
print(result)


from math import sqrt # to import perticular function
result = sqrt(9)
print(result)
        
from math import * # it will import all functions of math moduele
result1 = sqrt(49)
result2 = pi
print( result1,"\n",result2)

#as keyword
import math as m
from math import sqrt as sq    # used to give short form

print(m.sqrt(9))
print(sq(9))

# dir keyword
print(dir(math)) # it will show all functon of math moduele
print(type(m.pi))   # data type of function
