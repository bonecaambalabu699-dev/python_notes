# there are 4 types of arguement
def arg(a=10,b=20):
    calculator = ( a + b ) / 2
    print(calculator)

# default arguement
arg() # if no argument is given then it will show default argument

# normal, sequence wise arguement
arg(1,2) # if arguement is given it wont show default argeument anymore

# key word arguement
arg(b=10,a=1) # it stores memory location,now b will only saved in b para meter and a in a


# required arguement
def req(arg1,arg2=1 ):
    avg = (arg1+arg2)/2
print(req(2)) # here l is required arguement, cuz it dont have default value


# keyword arbitary arguement
def key(*number):
    counter = 0
    for i in number:
        counter += i
    if (len(number) > 0):
        print( counter / len(number))
    else:
        print("somthing went wrong")
key(1,2,3,4,5,6)



