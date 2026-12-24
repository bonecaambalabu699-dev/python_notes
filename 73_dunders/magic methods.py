# these are knowns as magic methods and each method hav different functions
class employee:
    name = "anjum"
    age = 18
    def __len__(self):
        i = 0
        for character in self.name:
            i = i + 1
        return i
b = employee()
b.name = "anjumkumar tarniprasad tripathy"
print(len(b)) # it calls the __len__ funcion


from emp import employee
b = employee()
print(b)