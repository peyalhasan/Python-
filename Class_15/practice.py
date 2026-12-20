'''
1. What is object-oriented programming(OOP)?
Answer: OPP is a way of organizing a program around objects. An object combines data (attributes) and actions (methods).
'''

'''
2. What is a class? 
Answer: A class is a blueprint for createing objects. It's describes the data and actions  it's objects can have. 

For Example: 
'''

class Student: 
    pass

peyal = Student()
peyal.roll = 2262091028
peyal.sgpa = 3.77



print(peyal.roll)
print(peyal.sgpa)


'''
3. What is an object? 
Answer: An object is one  particular instance created from a class.
If Student is the blueprint, peyal = Student() crates one student object.

4. What is an attribute? 
Answer: An attribute is data associated with an boject or a class.
Example: peyal.roll can hold peyal's roll number. It's a attribute
'''

class Student:
    def set_value(self, roll, gpa):
        self.roll = roll
        self.gpa = gpa

    def display(self):
        print(f"Roll = {self.roll}, GPA = {self.gpa}")

kamal = Student()
kamal.set_value(10, 3.75)
kamal.display()

'''
5. What is a method? 
Answer: A method is a function defined in a class. It describes an action the class's objects can perform, such as kamal.display() showing a student's information.
'''

'''
6. What is the difference between a class and object? 
Answer: A class is a blueprint; and object is a specific instance made from it. One Student class can create many objects, and each can have different data. 
'''

'''
7. What is the difference between an attribute and a method? 
Answer: An attribute stores information, such as Student.name. A method performs and action, such as student.display().
'''

'''
8. What does {self} mean in Python? 
Answer: self refers to the current object inside an instance method. In kamal.display(), python pass kamal as self automatically.selfnroll means the roll attribute of that object.
'''

class Student:
    def __init__(self):
        self.section = "A"

    def display(self):
        print(f"Section = {self.section}")

kamal = Student()
kamal.display()  # Section = A

'''
9. What is Constructors __init__? 
Answer: __init__ is an linitializer that called automatically when an object is created. It initializes the object's attributes. For example, Student('kamal) can pass 'Kamal' to __init__ to set the student's name.
'''

'''
10. 
'''