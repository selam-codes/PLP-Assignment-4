# Assignment 1: Design your own class
class Book:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year
    
    def description(self):
        return f"{self.title} by {self.author} ({self.year})"
    
book1 = Book("The Unthered Soul", "Michael Singer", 2007)
print(book1.description())

class FictionBook(Book):
    def __init__(self, title, author, year, genre):
        super().__init__(title, author, year)
        self.genre = genre
    
    def description(self):
        return f"{self.title} by {self.author} ({self.year}) - Genre: {self.genre}"

book2 = FictionBook("The Alchemist", "Paulo Coelho", 1988, "Adventure")
print(book2.description())

# Activity 2: Polymorphism Challenge

class Vehcile:
    def move(self):
        pass

class Car(Vehcile):
    def move(self):
        return "Driving 🚗"
    
class Bicycle(Vehcile):
    def move(self):
        return "Pedaling 🚲"
    
class Airplane(Vehcile):
    def move(self):
        return "Flying ✈️"

car1 = Car()
bicycle1 = Bicycle()        
airplane1 = Airplane()
for vehicle in (car1, bicycle1, airplane1):
    print(vehicle.move())