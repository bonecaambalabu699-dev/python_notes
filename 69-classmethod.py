# used to change class variable
class car:
    company = "buggati"

    @classmethod
    def changecompany(cls,newComp):
        cls.company = newComp


    def info(self):
        print(f"i am {self.name} and company name is {self.company}")

b = car()
b.changecompany("tesla")



a = car()
a.name = "anjum"
a.info()


