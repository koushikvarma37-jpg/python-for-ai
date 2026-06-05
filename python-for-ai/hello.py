class animal:
    def __init__(self,name):
        self.name=name
    def sleep(self):
        print(f"{self.name} is sleeping")
    def bark(self):
        print(f"{self.name} is barking")
class dog(animal):
    def eat(self):
        print(f"{self.name} is eating")
dog1=dog("tommy")
dog1.eat()
dog1.sleep()
dog1.bark()
