class car():
    def __init__(self,name):
        self.name = name

    def getter(self): # used to read
        return self.name

    def setter(self,new_name): #used to set
        self.name = new_name
    

c = car("buggati")
print(c.getter())

c.setter("Lambo")
print(c.getter())