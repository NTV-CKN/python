from dataclasses import dataclass


@dataclass  # use this annotation, it will generate __eq__, __init__,...
class SimpleClass:
    i = 9

    def __init__(self, fullName, isCreateAge):
        if (isCreateAge):
            self.age = 19
        self.__fullName = fullName
        self.__address = "Mai Chi Tho"

    def greeting(self):
        print("Hello", self.__fullName)

    @staticmethod
    def printGreeting():
        print("Hi there, I'm a static method")


SimpleClass.printGreeting
print(SimpleClass.i)

simple1 = SimpleClass("Nguyen Truong Vu", False)
simple1.greeting()
simple1.printGreeting()

simple2 = SimpleClass("Nguyen Truong Vu", False)
print(simple1, simple2, simple1 == simple2, simple1 is simple2)

simple3 = SimpleClass("Nguyen Truong Vu", True)
# print(simple1.age, simple3.age) #=> AttributeError
ageOfSimple = getattr(simple1, "age", "Instance of simple1 is not contain age")
print(ageOfSimple, simple3.age)