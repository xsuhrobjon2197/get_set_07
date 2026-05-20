#8-m
class Animal:
    def __init__(self, name, age):
        self.name = name
        self.__age = age
        
    @property
    def age(self):
        return self.__age
    
    @age.setter
    def age(self, yangi):
        self.__age = yangi
        
a1 = Animal("Sher", 5)
print(a1.age)

res = a1.age
print(res)

a1.age = 6
print(a1.age)
