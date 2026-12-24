'''
 it will repeate its function uintil any condition get true


 there are 2 types of loop

 '''
# for loop
a = 'anjum kumar tripathy'
for i in a:
    print(i)


colours = ['red', 'blue', 'green', 'yellow', 'pink' ]
for i in colours:
    for j in colours:
        print(j)
#---------------------------------------------------------------------------------

num = 0
while (num<5):
    print(num)
    num += 1

z = 0
while True:
    print(z)
    z += 1
    if (z == 10):
        break
#-------------------------------------------------------------------------------
#range:- we can create list,tuple upto infinity no. with only giving range
#(start,stop,step)=(1,21,1)

lst= list(range(1,21))
for i in lst:
    print(i)
 

tup = tuple(range(1,21))
for i in tup:
    print(i)