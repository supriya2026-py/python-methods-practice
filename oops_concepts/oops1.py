#class and objest simplest

class Student:
    def __init__(self, name):
        self.name = name

    def say_hi(self):
        print("Hi, I am", self.name)

s1 = Student("Priya")
s1.say_hi()

s2 = Student("raj")
s2.say_hi()