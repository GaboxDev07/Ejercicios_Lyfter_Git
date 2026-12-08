
import os

from menu import display_menu, get_menu_option
from data import students_export_csv, students_import_csv
from actions import (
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

CSV_FILE = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "Students.csv"
)

def main():
    students = []

    while True:
        display_menu()
        option = get_menu_option()

        if option == 1:
            number_of_students = get_number_of_students()
            new_students = get_students_info(number_of_students)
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
            imported_students = students_import_csv(CSV_FILE)
            if imported_students:
                students = imported_students
                print(f"Here are the imported students from Students.csv: {imported_students}")

        elif option == 8:
            for student in students:
                print(repr(student['full_name']), repr(student['classroom']))

            students = delete_selected_student(students)

        elif option == 9:
            print("Goodbye!")
            break

if __name__ == "__main__":
    main()


# comment para que pueda hacer el pull request