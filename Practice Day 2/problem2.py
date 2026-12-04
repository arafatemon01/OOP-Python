class Person:
    def __init__ (self, name, age, height, weight):
        self.name = name
        self.age = age
        self.height = height
        self.weight = weight

class Cricketer (Person):
    def __init__ (self,name, age, height, weight):
        super().__init__(name, age, height, weight)
        super().__init__(name,age,height,weight)

    def __gt__(self, other):
        return self.age > other.age

sakib = Cricketer ("Sakib", 34,65,92)
musfiq = Cricketer ("rahim",36,64,99)

if sakib > musfiq:
    print (f"{sakib.name} is older than {musfiq.name}")
