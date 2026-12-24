# THIS IS  CLASS COMMON BLUEPRINT FOR EACH OBJECT
class Car:
    name = "unknown"
    max_speed = "unknown"
    catogary = "unknown"
    weight = "unknown"
    def information(self):
        print(f"the name of the car is {self.name} its max speed is {self.max_speed} its catogary is {self.catogary} and its weight is {self.weight}")

# THESE ARE OBJECT
a = Car()
a.name = "buggati"
a.max_speed = "480kmph"
a.catogary = "sports car"
a.weight = "2.7ton"
a.information()

b = Car()
b.name = "Tesla Model S"
b.max_speed = "322kmph"
b.catogary = "electric car"
b.weight = "2.2ton"
b.information()

c = Car()
c.name = "Rolls Royce Phantom"
c.max_speed = "250kmph"
c.catogary = "luxury car"
c.weight = "2.6ton"
c.information()

d = Car()
d.name = "Jeep Wrangler"
d.max_speed = "180kmph"
d.catogary = "off-road SUV"
d.weight = "2.0ton"
d.information()
