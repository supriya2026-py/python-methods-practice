#class and objest simplest

class Student:                                  # class is a blueprint,  student is name of blueprint
    def __init__(self, name):                   #__init__ is a constructor , runs automatically , self means a particular object
        self.name = name                        #self means a particular object

    def say_hi(self):
        print("Hi, I am", self.name)

s1 = Student("Priya")
s1.say_hi()

s2 = Student("raj")
s2.say_hi()