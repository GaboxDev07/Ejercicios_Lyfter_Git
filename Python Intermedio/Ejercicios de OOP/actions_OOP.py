import csv
from data_OOP import Student



def get_number_of_students():
    while True:
        try:
            number_of_students = int(input("How many students you want to enter?: "))
            if number_of_students <= 0:
                continue
            
            return number_of_students
        except ValueError:
            print(f"Please enter a number")


def get_valid_grade(prompt):
    while True:
        try:
            grade = float(input(prompt))
            if grade >= 0 and grade <= 100:
                return grade
            else:
                print(f"Please enter a valid grade from 0 to 100")

        except ValueError:
                print(f"Please enter a numeric value")


def get_students_info(number_of_students, existing_students):
    students = []
    
    for number in range (number_of_students):
        
        full_name = input("Enter the full name: ")
        while not valid_name(full_name):
            full_name = input("Enter the full name: ")

        classroom = input("Enter the class room: ")
        while not valid_classroom(classroom):
            classroom = input("Enter the class room: ")


        while students_already_exist(existing_students + students, full_name, classroom):
            full_name = input("Enter the full name: ")
            while not valid_name(full_name):
                full_name = input("Enter the full name: ")

            classroom = input("Enter the class room: ")
            while not valid_classroom(classroom):
                classroom = input("Enter the class room: ")


        grades = {
        "spanish": get_valid_grade("Enter the grade in Spanish assignment: "),
        "english": get_valid_grade("Enter the grade in English assignment: "),
        "social_studies": get_valid_grade("Enter the grade in Sociales assignment: "),
        "science": get_valid_grade("Enter the grade in Science assignment: ")
        }


        students.append(Student(full_name, 
                                classroom, 
                                grades['spanish'],
                                grades['english'],
                                grades['social_studies'],
                                grades['science']
                                ))
    return students


def students_already_exist(students, full_name, classroom):
    for student in students:
        if student.full_name.strip().lower() == full_name.strip().lower() and student.classroom == classroom:
            print("Student already exist in database.")
            return True
    return False


def valid_name(full_name):
        if not full_name.strip():
            print("The full name is empty, please enter a valid name")
            return False

        for char in full_name:
            if char.isdigit():
                print("The name contains a number, please enter the name with only letters.")
                return False
        return True


def valid_classroom(classroom):
    if not classroom.strip():
        print("The classroom is empty, please enter a valid name")
        return False

    if len(classroom) != 3:
        return False

    if not classroom[0].isdigit() or not classroom[1].isdigit():
        return False

    if not classroom[2].isalpha():
        return False
    return True


def display_students(students):
    for student in students:
        print(f"Full Name: {student.full_name}")
        print(f"Classroom: {student.classroom}")
        print(f"Spanish grade: {student.spanish}")
        print(f"English grade: {student.english}")
        print(f"Sociales grade: {student.social_studies}")
        print(f"Science grade: {student.science}")
        print("-"* 40)


def calculate_average_grade(student):

    number_of_subjects = 4

    total_grades = sum([student.spanish,student.english,student.social_studies,student.science])

    individual_average_grade = total_grades / number_of_subjects

    return individual_average_grade


def calculate_class_average(students):
    total_class_grades = 0

    if not students:
        return 0

    for student in students:
        individual_average_grade = calculate_average_grade(student)

        total_class_grades = individual_average_grade + total_class_grades

    class_average = total_class_grades / len(students)

    return class_average


def get_top_students(students):
    top_students = []

    for student in students:
        students_average = calculate_average_grade(student)
        students_info = {
            "Full Name": student.full_name,
            "Classroom": student.classroom,
            "average": students_average
        }
        top_students.append(students_info)

    sorted_students = sorted (
        top_students, 
        key = lambda student: student['average'], 
        reverse=True
        )

    return sorted_students[:3]


def display_top_students(top_students):
    for student in top_students:
        print(f"Full Name: {student['Full Name']}")
        print(f"Classroom: {student['Classroom']}")
        print(f"Average: {student['average']:.2f}")
        print("-" * 40)


def failed_students(students):
    failed_students = []

    for student in students:
        has_failed = False
        if student.spanish < 60:
            has_failed = True

        if student.english < 60:
            has_failed = True

        if student.social_studies < 60:
            has_failed = True

        if student.science < 60:
            has_failed = True

        if has_failed:
            failed_students.append(student)

    return failed_students


def show_failed_students(failed_students):
    for student in failed_students:
        print(f"Full Name: {student.full_name}")
        print(f"Classroom: {student.classroom}")

        if student.spanish < 60:
            print(f"Spanish grade: {student.spanish}")

        if student.english < 60:
            print(f"English grade: {student.english}")

        if student.social_studies < 60:
            print(f"Sociales grade: {student.social_studies}")

        if student.science < 60:   
            print(f"Science grade: {student.science}")

        print("-"* 40)

def delete_selected_student(students):
    full_name = input("Enter the student's full name: ")
    classroom = input("Enter the student's class room: ")
    student_found = False

    for student in students:
        if full_name.strip().lower() == student.full_name.strip().lower() and classroom.strip().lower() == student.classroom.strip().lower():
            student_found = True
            print(f"Full Name: {student.full_name}, classroom: {student.classroom}")

            while True:
                confirmation = input("Are you sure you want to delete this user ? (Y/N)")
                confirmation  = confirmation.upper()
                if confirmation == "Y":
                    students.remove(student)
                    return students

                elif confirmation == "N":
                    print("You cancel the request.")
                    return students

                else:
                    print("Enter a valid option (Y/N)")

    if student_found == False:
        print("The student you are looking for does not exist")

        return students




def main_students_management(students):
    print("Bienvenido al programa de control de estudiantes.")
    get_number_of_students
    get_valid_grade
    get_students_info
    display_students
    calculate_average_grade
    calculate_class_average
    get_top_students
    display_top_students
    failed_students
    show_failed_students
    delete_selected_student



