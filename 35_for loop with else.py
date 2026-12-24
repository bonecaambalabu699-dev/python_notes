for i in range(1,10):
    print(i)
    if i == 4:
        print("loop finished")
else:
    print("sorry ")
    
for i in range(1,10):
    print(i)
    if i == 4:
        print("loop finished")
        break # after break statement else wont run
else:         # it will run after for loop finish its function
    print("sorry ")


i = 0
while i<10:
    i = i + 1
    if i == 8:
        break # after break statement else wont run
else:         # it will run after for loop finish its function
    print("sorry ")