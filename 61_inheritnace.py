class person:
    def __init__(self,name,age,height,weight):
        self.name = name
        self.age = age
        self.height = height
        self.weight = weight
    def display_person_info(self):
        print(f"{self.name}\n{self.age}\n{self.height}\n{self.weight}")

class health(person):
    def __init__(self,name,age,height,weight,apetite,gymination):
        super().__init__(name,age,height,weight)
        self.apetite = apetite
        self.gymination = gymination

    def display_health_info(self):
        super().display_person_info()
        print(f"{self.apetite}\n{self.gymination}") 

obj1 = health("anjum",19,"5.7 feet","47kg","omnivore","false")
obj1.display_health_info()
