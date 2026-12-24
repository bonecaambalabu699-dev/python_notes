class c1:
    def __init__(self):
        self.name = "anjum"
a = c1()
print(a.name)


class c2:
    def __init__(self):
        self.__name = "anjumkumar" #now it is private due to __
a = c2()
print(a.__name) # it will show error cuz it is now private variable
print(a._c2__name)



class c3(c2):
    a = c3()
    print(a._name)
