class Car:
    def __init__(self, color, speed):
        self.color = color      # Instance variable
        self.speed = speed      # Instance variable
    def fun(self):
        print(f"colour of the car is {self.color} and its speed is {self.speed}")



car1 = Car("Red", 120)
car1.fun()
car2 = Car("Blue", 150)
car2.fun()




class Car:
    wheels = 6 # class variable

    def __init__(self, color, speed):
        self.color = color 
        self.speed = speed 
    def fun1(self):
        print(f"colour of the car is {self.color} and its speed is {self.speed} and having {self.wheels} wheels")

car1 = Car("Red", 120)
car1.wheels = "10"
car1.fun1()

car2 = Car("Blue", 150)
car2.fun1()



# if interpreter does not found self.wheeles of instance variavle then it will go to class variable
