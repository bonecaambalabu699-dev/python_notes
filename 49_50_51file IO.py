# it is used to handle files 
'''
IT TAKES 2 ARGUEMENT
1st file name
2nd mode :- "r" = read, "w" = write, "a" = append


r mode is default if no mode is given in arguement
'''
#READ MODE
f = open("one.txt","r")
text = f.read() # it will store text of given file in text variable only for reading purpose
print(text)

# WRITE MODE
f = open("one.txt","w")
f.write("no hehe boi") # it will delete all data and write data given inside arguement
f.close()

# APPEND MODE
f = open("one.txt","a")
f.write("has written new sentence")
f.close()

# CREATE
f = open("one2.txt","w") # it will create the file if no such file exists
text = f.write('new file')
print(text)

# easy version
with open("one.txt","a") as f:
    f.write("new sentence")

# READLINE
f = open("one.txt",'r')
while True:
    lines = f.readline() # read each line of code one by one
    print(lines)
    if  not lines:
        break

f = open("one.txt","w")
lines = ["line1\n",'line2\n',"line3\n"]
f.writelines(lines)
f = open("one.txt","r")
read = f.read()
print(read)
f.close()

with open("one.txt","r") as f:
    data = f.read(5)
    print(data)
    f.seek(10) # it will skip first 10 character
    data = f.read(5) # it will store 5 character after skipping 10 character
    print(data)
    f.close()


with open("one.txt","r") as f:
    f.seek(10)
    print(f.tell()) # it will tell from which position we r strating  
    data = f.read(5) 
    print(data)
    f.close()


with open("one.txt","w") as f:
    f.write("hellow world")
    f.truncate(5) # only 5 character will be written in file
    f.close()