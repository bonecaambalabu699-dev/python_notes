
set0 = {
    5,6,7,8,9,2,3,4,5
}
set1 = {
    1,2,3,4,5,6,7,8
}
set2 = {
    5,6,7,8,9,1,
}

set1 = { 1, 2, 3, 4, 5}
set2 = { 4, 5, 6, 7, 8}
print(set1.union(set2))  # eleminates common digits

set1 = { 1, 2, 3, 4, 5}
set2 = { 4, 5, 6, 7, 8}
print(set1.intersection(set2)) # eliminates uncommon number


set1 = { 1, 2, 3, 4, 5}
set2 = { 4, 5, 6, 7, 8}
set1.update(set2) # it adds the elements of set2 in set1
print(set1)

set0 = { 1, 2, 3, 4, 5}
set = { 4, 5, 6, 7, 8}
set0.symmetric_difference(set) # it will add the common elements of seto and set in set0 
print(set0)

set0 = { 1, 2, 3, 4, 5}
set = { 4, 5, 6, 7, 8}
print(set0.isdisjoint(set)) # it will show is there is intersection between sets
print(set0.difference(set)) # show the difference of both set

s  = { 1, 2, 3, 4, 5}
s1 = {3, 4, 5} 
print(s.issuperset(s1)) # all element of s1 is present in s or not
print(s1.issubset(s)) 


a = { 1, 2, 3, 4, 5, 6, 7, 8}
a.add(69) # used to add any data
print(a) 

a.remove(69) # it is used to remove given data, it wil show error if given data is not present
print(a) 

a.discard(69) #it is used to remove given data, it wont show any kind of error if data is not present
print(a)

print(a.pop()) # it will randomly remove any data


a = { 1, 2, 3, 4, 5, 6, 7, 8}
a.clear() # it will remove whole data from set
del a # It will delete whole set 
