class dog:
    def __init__(self,name,age,breed):
        self.name = name
        self.age = age
        self.breed = breed

    def bark(self):
        print("dog is barking")
    def eat(self):
        print("dog is eating")


dog1 =dog("Bob",3,"Mongrel")
print(dog1.name,dog1.age,dog1.breed)
dog2 =dog("Perry",4,"Husky")
print(dog2.name,dog2.age,dog2.breed)
dog3 =dog("Vonny",5,"Pitbull")
print(dog3.name,dog3.age,dog3.breed)
dog4 =dog("Bodo",6,"German Shepherd")
print(dog4.name,dog4.age,dog4.breed)

