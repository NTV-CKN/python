from abc import ABC, abstractmethod


class Animal(ABC):

    def __init__(self, type, weight, height):
        self._type = type
        self._weight = weight
        self._height = height

    @property
    @abstractmethod
    def tmp(self):
        pass

    @tmp.setter
    @abstractmethod
    def tmp(self, value):
        pass

    @abstractmethod
    def eating(self):
        pass

    @abstractmethod
    def voice(self):
        pass


class Dog(Animal):
    def __init__(self, type, weight, height, tail, name):
        super().__init__(type, weight, height)
        self.tail = tail
        self.__name = name

    @property
    def tmp(self):
        print(self.__name)

    @tmp.setter
    def tmp(self, value):
        self.__name = value

    def eating(self):
        print("yummy")

    def voice(self):
        print("go go")


dog = Dog("long-haired dog breeds", "50 lbs",
          "27 inchs", "Long", "Afghan hound")

dog.eating()
print(dog._height)
dog.tmp
dog.tmp = "dafafa"
dog.tmp