

class Student():
    def __init__(self,full_name,classroom,spanish, english, social_studies, science):
        self.full_name = full_name
        self.classroom = classroom
        self.spanish = spanish
        self.english = english
        self.social_studies = social_studies
        self.science = science


def create_student(student_list):
    full_name = input("Enter your full name: ")
    classroom = input("Enter your classroom: ")
    spanish = float(input ("Enter the spanish's grade: "))
    english = float(input("Enter the english's grade: "))
    social_studies = float(input ("Enter the social_studies grade: "))
    science = float(input("Enter the science grade: "))

    student_list.append(
        Student(full_name, classroom, spanish, english, social_studies, science))



students.append(Student(full_name, 
                        classroom, 
                        grades['spanish'],
                        grades['english'],
                        grades['social_studies'],
                        grades['science']
                        ))



def calculate_average_grade(student):

    number_of_subjects = 4

    total_grades = sum(student.spanish,student.english,student.social_studies,student.science)

    individual_average_grade = total_grades / number_of_subjects

    return individual_average_grade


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
