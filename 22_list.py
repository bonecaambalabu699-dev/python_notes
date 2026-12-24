# it is used stored to multiple data in single variable
# square brackets is used
# it is mutable
# it is itrable

lst = [1, True, 'anjum', 3, 4, 5, 6, 7, 8, 9, 0]

# to check weather any data is stored in list or not
if 8 in lst:
    print("yes")
else:
    print("no")

#slicing in list
print(lst[0:7:2])  # start:stop-1:skip
print(lst[::-1]) #reverse

#list comprehension
# creating list direct using condition , statement and rangefunction
list23 = [i for i in range(20) if i%2==0]
print(list23)