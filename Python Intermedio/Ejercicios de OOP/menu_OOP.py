
import os

CSV_FILE = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "Students.csv"
)


from data_OOP import students_export_csv, students_import_csv
from actions_OOP import (
    get_number_of_students,
    get_students_info,
    display_students,
    get_top_students,
    calculate_class_average,
    display_top_students,
    failed_students,
    show_failed_students,
    delete_selected_student
)

def display_menu():
    print("""
    "===== STUDENT MANAGEMENT SYSTEM ====="
    
    1. Register students
    2. Display all students
    3. Display top 3 students
    4. Display class average
    5. Display failed students
    6. Export students to CSV
    7. Import students from CSV
    8. Delete a student
    9. Exit""")

def get_menu_option():
    while True:
        try:
            selected_option = int(input("Select one option: "))

            if selected_option >= 1 and selected_option <= 9 :
                return selected_option
            
            else: 
                print(f"Please enter a valid option 1 - 9 ")

        except ValueError:
            print(f"Please enter a valid option  1 - 9 ")


def run_menu(students):

    while True:
        display_menu()
        option = get_menu_option()

        if option == 1:
            number_of_students = get_number_of_students()
            new_students = get_students_info(number_of_students, students)
            students.extend(new_students)
            

        elif option == 2:
            if students:
                display_students(students)
            else:
                print("No Students have been registered yet.")
            

        elif option == 3:
            if students:
                top_students = get_top_students(students)
                display_top_students(top_students)
            else:
                print("No students have been registered yet.")
            

        elif option == 4:
            if students:
                print(f"Here is the class average grade: {calculate_class_average(students)}")
            else:
                print("No students have been registered yet.")
            

        elif option == 5:
            failed_students_list = failed_students(students)
            if failed_students_list:
                print(f"These are the students that failed:") 
                show_failed_students(failed_students_list)
            else:
                print("There are no failed students.")

        elif option == 6:
            students_export_csv(CSV_FILE, students)

        elif option == 7:
            print(f"Here are the imported students from Students.csv:")
            imported_students = students_import_csv(CSV_FILE)
            if imported_students:
                display_students(imported_students)
                students = imported_students


        elif option == 8:
            for student in students:
                print(repr(student.full_name), repr(student.classroom))

            students = delete_selected_student(students)

        elif option == 9:
            print("Goodbye!")
            break
    return students
