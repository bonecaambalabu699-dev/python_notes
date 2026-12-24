# set is used to store data without repeating any data
s = {1, 2, 3, 4, 5, 6, 1, 3, 4, 3, 4, 1, 4}
print(s)

s = {}
print(type(s)) # we have to write different code for empty set
s = set()
print(type(s)) # this is code of empty set

s = { False, "anjum", 3, "nigg", True, 6, 7, "tripathy", 9, 10}
for i in s:
    print(i) # we dont get ordered value in sets
