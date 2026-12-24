#IT IS USED TO INITIALIZE TEMPLATE OF CLASS
class emp:
    def __init__(self,name,salary,age,gender):
        self.name = name
        self.salary = salary
        self.age = age
        self.gender = gender
    def display(self):
        print(f"name is {self.name}, salary is {self.salary}, age is {self.age}, gender is {self.gender}")
    
a = emp("anjum",100000,19,"M")
a.display()