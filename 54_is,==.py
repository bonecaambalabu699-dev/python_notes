a = 1
b = "1"
print(a is b) # same memory location
print(a == b) # same value

a = 1
b = 1
print(a is b) # these both have same memory location cuz both have constant value eg:- a = 1 = b
print(a == b) # same value

a = [1,2,3,4]
b = [1,2,3,4]

print(a is b) # list is mutable thats why both hav different memory location
print(a == b) # same value

a = (1, 2, 3, 4)
b = (1, 2, 3, 4)
print(a is b) # same memory location, cuz tuple is immutable
print(a == b) # same value

a = None
b = None
print(a is b) # same memory location
print(a == b) # same value
