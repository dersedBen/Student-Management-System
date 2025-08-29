from student import Student
from student_repo import DataBase

class Service:
    def __init__(self, db):
        self.db = db
        self.db.create_table()

    
    def add_student(self, student_id, name, age, grade):
        if int(age) <= 15:
            return "Age must be greater than 15"
        if grade <= 70:
            return "Grade must be greater than 70"
        a_student = Student(student_id, name, age, grade)
        self.db.add_student(a_student)
        return "Student has been added"

    def get_students(self):
        return self.db.get_students()

    def delete_student(self, student_id):
        res = self.db.delete_student(student_id)
        return res        

    def closeConnection(self):
        self.db.closeConnection()
            
