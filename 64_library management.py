i = 0
class Lib:
    def __init__(self):
        self.no_of_books = 0
        self.Books_name = []

    def mainfun(self,book_name):
        self.Books_name.append(book_name)
        self.no_of_books = len(self.Books_name)

    def info(self):
        print(f"number of books is {self.no_of_books} and name of books is:- ")
        for book in self.Books_name:
            print(book)

library_books = Lib()
while (i < 100):
    i += 1
    book = input("enter name of book:- ")
    library_books.mainfun(book)
    
library_books.info()