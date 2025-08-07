class Animal:
    def __init__(self, nome: str):
        self.nome = nome

    def fazer_som(self):
        return f"Som genérico de {self.nome}"
    
    def __str__(self):
        return f"Animal: {self.nome}"

class Dog(Animal):
    pass    

class Cat(Animal):
    pass

dog = Dog("Rex")
print(dog)
print(dog.fazer_som()) 

cat = Cat("Mia")
print(cat)
print(cat.fazer_som())  