from time import sleep


class Animal:
    isMammal= True

    def sound(self):
        print("Animal is making a sound") #this is the Parent/Super/Base class

class Cat(Animal):
    hasFur = True
    def sleep(self):
        print("Cat is sleeping")

class Cow(Cat):#borrrowing/Inheriting the common variables
    hasHorns = True
    def eat(self):
        print("Cow is eating")
#the cat and cow classes  are Child/Sub/Derived classes

mycat=Cat()
print(mycat.sleep())
cow=Cow()
print(cow.sound())

