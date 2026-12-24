a = {
    1:23,
    2:34,
    3:78,
    4:99,
}
b = {
    11:23,
    22:34,
    35:89
}
a.update(b)
print(a) # to mearge 2  dict
a.clear() #to remove all data from dictionary
a.pop(3) # to remove any data from its key
a.popitem() # will delete last data
del a # it will delete whole disctionary
del a[4] # it will delete only the key 4 in dic a
 