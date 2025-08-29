import sqlite3
import sys
from student_repo import DataBase
from student_service import Service

import textwrap #using this to make code neater with multiline indents

if __name__ == "__main__":
    prompt = """
        Student Management System
            1. Add Student
            2. View Students
            3. Delete Student
            4. Exit
        Enter your choice:
    """
    db = DataBase()
    serv = Service(db)
    
    while True:
            inp = input(textwrap.dedent(prompt))
            if inp == "1":
                while True:
                    try:
                        Student_id = int(input("Enter Students ID:"))
                        break
                    except ValueError:
                        print("Error: Enter a number")
                Name = input("Enter Students Name:")
                    
                while True:
                    try:
                        Age = int(input("Enter Students Age(Greater than 15):"))
                        break
                    except ValueError:
                        print("Error: Enter a number")
                while True:
                    try:
                        Grade = int(input("Enter Students Grade(Greater than 70):"))
                        break
                    except ValueError:
                        print("Error: Enter a number")
                try:
                    print(serv.add_student(Student_id, Name, Age, Grade))
                except sqlite3.IntegrityError:
                    print("A student already has that ID")
            elif inp == "2":
                print(serv.get_students())
            elif inp == "3":
                while True:
                    try:
                        Student_id_delete = int(input("Enter the ID for the student you want to delete:"))
                        break
                    except ValueError:
                        print("Error: Enter a number")
                res = serv.delete_student(Student_id_delete)
                if res:
                    print("Student has been deleted")
                else:
                    print("That student does not exist")
                
            elif inp == "4":
                serv.closeConnection()
                print("Closing this program")
                break
            else:
                print("Invalid choice, please enter a number from 1 - 4")
    sys.exit()
