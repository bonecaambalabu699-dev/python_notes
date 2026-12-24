#used to copy functions of class to another class
class health():
    def __init__(self,age,weight,height):
        self.age = age
        self.weight = weight
        self.height = height
    def fun(self):
        print(f"the weight is {self.weight} age is {self.age} and height is {self.height} ")

class new_health(health):
    pass

obj1 = health(19,47,5.7)
obj2 = new_health(19,47,5.7)
obj2.fun()
