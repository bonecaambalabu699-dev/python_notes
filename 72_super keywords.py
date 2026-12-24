# USED TO CALL METHODS FROM CHILD CLASS TO PARENTS CLASS
class employee:
    def __init__(self,age,name):
        self.age = age
        self.name = name

class employee1(employee):
    def __init__(self,age,name,height):
        super().__init__(age,name) #it will transport variable form form parent class
        self.height = height



a = employee1(18,"anjum",5.6)
print(a.height)