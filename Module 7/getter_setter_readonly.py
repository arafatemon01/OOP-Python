class User:
    def __init__(self, name, age, money):
        self._name = name
        self._age = age
        self.__money = money

    @property
    def age (self):
        return self._age

    @property
    def salary (self):
        return self.__money

    @salary.setter
    def salary (self, value):
        if value < 0:
            raise ValueError ("Salary cannot be negative")
        self.__money += value

samsu = User ('Kapa', 21, 12000)
print(samsu.age)
print(samsu.salary)
samsu.salary = 4500
print (samsu.salary)