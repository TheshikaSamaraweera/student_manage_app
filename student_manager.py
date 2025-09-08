# student_manager.py
from student import Student

class StudentManager:
    def __init__(self):
        self.students = []

    def add_student(self, roll, name, age, grade):
        student = Student(roll, name, age, grade)
        self.students.append(student)
        print("✅ Student added successfully!\n")

    def view_students(self):
        if not self.students:
            print("No students found.\n")
            return
        print("\n--- Student List ---")
        for s in self.students:
            print(s)
        print()

    def search_student(self, roll):
        for s in self.students:
            if s.roll == roll:
                print(f"Found: {s}\n")
                return
        print("❌ Student not found.\n")

    def update_student(self, roll, name, age, grade):
        for s in self.students:
            if s.roll == roll:
                s.name = name
                s.age = age
                s.grade = grade
                print("✅ Student updated successfully!\n")
                return
        print("❌ Student not found.\n")

    def delete_student(self, roll):
        for s in self.students:
            if s.roll == roll:
                self.students.remove(s)
                print("🗑️ Student deleted successfully!\n")
                return
        print("❌ Student not found.\n")
