# without enum
a = [1, 2, 3, 69, 5, 6, 7]
index = 0
for i in a:
    if ( index == 3 ):
        print("three")
        break
    index += 1

# with enum
a = [1, 2, 3, 69, 5, 6, 7, 1, 2, 3, 69, 5, 6, 7]
for index, i in enumerate(a):
    if index == 4:
        print("4th index is printed")

a = [1, 2, 3, 69, 5, 6, 7, 1, 2, 3, 69, 5, 6, 7]
for index, i in enumerate(a,start=0): #setting staring point of enumerator
    if index == 4:
        print("4th index is prinded")
