import sqlite3
from student import Student

class DataBase:
    def __init__(self):
        self.connec = sqlite3.connect("students.db")
        self.cur = self.connec.cursor()

    def create_table(self):
        self.cur.execute("""
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY,
                name TEXT,
                age INTEGER,
                grade INTEGER
            )
        """)
        self.connec.commit()

    def add_student(self, student):
        data = (student.student_id, student.name, student.age, student.grade)
        self.cur.execute("INSERT INTO students (id, name, age, grade) VALUES(?, ?, ?, ?)", data)
        self.connec.commit()

    def get_students(self):
        res = self.cur.execute("SELECT id, name, age, grade FROM students")
        return res.fetchall()

    def delete_student(self, student_id):
        self.cur.execute("DELETE FROM students WHERE id = ?", (student_id,))
        self.connec.commit()
        WorkedOrNot = self.cur.rowcount > 0
        return  WorkedOrNot #This will return True if a row was deleted

    def closeConnection(self):
        self.connec.close()
