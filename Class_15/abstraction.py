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


class A:
    def show(self):
        print("A")

class B(A):
    pass

class C(A):
    def show(self):
        print("C")

class D(B, C):
    pass

D().show()  # C
print([cls.__name__ for cls in D.__mro__])
# ['D', 'B', 'C', 'A', 'object']