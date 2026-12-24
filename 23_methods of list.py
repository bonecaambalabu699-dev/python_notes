a = [1, 2, 3, 4, 5, 6, 7, 8, 8, 9, 10]


a.append(7) # it will add 7 at last
print(a)

a.sort() # assembling data into increasing order 
print(a)

a.sort(reverse=True) # assembles data into decreasing order 
print(a)

a.reverse() # it will reverse the sequence of data stored in variable
print(a)

print(a.index(8)) #it will give the index no of 8 of its 1st occurance

print(a.count(8)) # it will show how many time is given data repeated

m = a.copy()
m[0] = 1000 # it will prevent the changes in originl list
print(a)
print(m)

a.insert(3, 400)  # it will add data respective to given index number (index,data)
print(a)

b = [10, 20, 30, 40]
a.extend(b)  # it will append the value of given list into a
print(a)

print(a + b)  # concatenation

a.pop(1) # deletig data from indexing no
print(a)

a.clear() # it is used to clear all data at once
print(a)

a = [1, 2, 3, 4, 5, 6, 7, 8, 8, 9, 10]

print(max(a)) # to find maximum value in given list

print(min(a)) # to find minimum value in given list

b = [1, 2, 3, 4, 5, 6, 7]
set1 = set(a)
set2 = set(b)  # used to find common data 
set3 = set2.intersection(set1)
print(set3)
