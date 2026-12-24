#it is used to process with different type form of data
class car:
    def __init__(self,speed,colour):
        self.speed = speed
        self.colour = colour
    def fun(self):
        print(f"colur of car is {self.colour} and its speed is {self.speed}")


    @classmethod
    def simplify(cls,str):
        return cls(str.split("-")[0],str.split("-")[1])


a = car(480,"black")
a.fun()


str = "300-blue" # if data is in this format
b = car.simplify(str) 
b.fun()   