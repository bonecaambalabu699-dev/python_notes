#DIR METHOD :-  it is used to know how many and which type of methods are present in given Object
a = [1,2,3,4,5]
print(dir(a))



#__DICT__:- THIS WILL SHOW ALL INSTANCE OF THE OBJECT
class anjum:
    def __init__(self,age,height):
        self.age = age
        self.height = height

b = anjum(18,5.1)
print(b.__dict__)

#HELP METHOD:- it is used to get whole info about any object
print(help(anjum))