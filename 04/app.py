class Animal:
    def __init__(self, name):
        self.name = name
        
    def make_sound(self):
        return "Zwierzę wydaje dźwięk."

class Dog(Animal): 
    def __init__(self, name):
        super().__init__(name)
        
    def make_sound(self):
            return f"{self.name} szczeka: Hau! Hau!"

class Cat(Animal): 
    def __init__(self, name):
        super().__init__(name)
        
    def make_sound(self):
            return f"{self.name} miauczy: Miau! Miau!"
        
class Bird(Animal): 
    def __init__(self, name):
        super().__init__(name)
        
    def make_sound(self):
            return f"{self.name} ćwierka: Ćwir! Ćwir!"
    

animals = [Dog("Burek"), Cat("Mruczek"), Cat("Filemon"), Dog("Reksio"), Bird("Franek")]

for animal in animals:
    print(animal.make_sound())