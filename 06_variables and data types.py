'''
variable is somthing like container which holds our data

variable cant satrts with number
eg:- 1variable = data
instead
eg:- variable1 = data

we cant give space between variable
eg:- variable container = data
instead
eg:-variable_cotainer = data

further we can update or change the data

'''


variable1_container = 'data'



"""
there are total 6 types of data type 
1st numric
2nd boolean
3rd none type
4th sequence type
5th set type
6th mapping type

"""

print('numric type')
# there are 3 subdivision in numric type
#1st int,float,complex
"""
int = -infiniy to infiniy (whole number)
float = numbers in decimal + whole number 
complex = real part + imaginary part (1 + 2i)

"""
a = 69
b = 6.9
c = 6+9j

print(type(a))
print(type(b))
print(type(c))

print('boolean')
'''
output will be in true or false 
'''
d = 1
e = 2
print(e>d)
print(d>e)

print("none type")
""" 
there is no data in variable
this can be further updated
output will be none

"""
f = None 
print(f)


print("sequence type")
"""
there are 3 sub types 
string = sequence of character can only writtne in single or double quotation , data cant be changed only update 
list = it is writtne in square braces , mulple data can be stored , data can be changed 
tuple = opne braces , mulple data can be stored 

"""

my_string = ' sami nami na ee eee waka waka ee ee'
my_list = [1, 2, 3, 4,]
my_tuple = ('anjum', 'raj', 'pankaj')

print('set')
'''
 there is 2 sub types in set type 
 set and frozenset
 it remobes all duplicate or same data from vairable

 set:- writtin in curly braces and data can be changed

 frozenset:- is writtne in sq braces and data cant be changed 
'''
one = {1, 2, 3, 1, 2, 3, 4, 5, 1}
two = frozenset([1, 2, 3, 1, 2, 3, 4, 5, 1])
print(one)
print(two)


print("mapping / dicitionary type")
# it saves data in pairs , curly braces
data = {'name':'anjum', 'age':18, 'height':5.7, 'weight': '47kg' }
print(data) 