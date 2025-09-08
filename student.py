# student.py

class Student:
    def __init__(self, roll, name, age, grade):
        self.roll = roll
        self.name = name
        self.age = age
        self.grade = grade

    def __str__(self):
        return f"Roll: {self.roll} | Name: {self.name} | Age: {self.age} | Grade: {self.grade}"
