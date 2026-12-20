from abc import ABC, abstractmethod

class Greet(ABC):
    @abstractmethod
    def say_hello(self):
        pass

class English(Greet):

    def say_hello(self):
        return 'From English'

class Math(Greet):

    def say_hello(self):
        return 'From Math'


c = Math()

print(c.say_hello())