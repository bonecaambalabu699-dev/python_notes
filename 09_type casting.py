# to convert one data type into another is called as type casting
a = '1'
b = '2'
c = 1
d = 2
# converting into integer
print(int(a) + int(b))
print(str(c) + str(d))

# 2 TYPES OF CONVERSION 

# implicit typecasting :- python itself convert the data type
x = 6 # int
y = 3.54544 # float
print(x + y) #float



# explicit :- operator converts the data type
a = "anjum"
b = 10
b1 = str(b)
c = a + b1
print(c)