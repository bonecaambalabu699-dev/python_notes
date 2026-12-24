# we cant update tuple but we can convert tuple into list and then u can update then convert that again into tuple
a = (1, 2, 3, 4, 5, 6, 7, 1, 2, 3, 4, 4, 4, 7)
print(a)
b = list(a)
b[2] = 20
a = tuple(b)
print(a)

#concatination
tup1 = (1, 2, 3, 4)
tup2 = (5, 6, 7, 8)
tuplee = tup1 + tup2
print(tuplee)

A = (1, 2, 3, 4, 5, 6, 7, 1, 2, 3, 4, 4, 4, 7) # to find how many time one data is repeated
print(A.count(4))

print(A.index(3)) # index no of 1st occurance of 3
print(len(A))