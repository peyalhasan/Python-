class Parent:
    def show(self):
        print("This is the parent")

class Child(Parent):
    def show(self):
        super().show()
        print("This is the child")

class GrandChild(Child):
    def show(self):
        super().show()
        print("This is the grandchild")

# Calling show() on GrandChild triggers the entire chain
GrandChild().show()

def factorial(n):
    if n == 0 or n == 1:  # base case
        return 1
    return n * factorial(n - 1)

print(factorial(5))  # 120


# Fibonacci Series

num = 10

n1,n2 = 0,1

print('Fibonacci Series:', n1, n2, end=' ')

for i in range(2, num):
    n3 = n1 + n2
    n1 = n2
    n2 = n3

    print(n3, end=' ')