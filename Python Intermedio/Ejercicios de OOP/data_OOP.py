
import csv
import os
CSV_FILE = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "Students.csv"
)


class Student():
    def __init__(self,full_name,classroom,spanish, english, social_studies, science):
        self.full_name = full_name
        self.classroom = classroom
        self.spanish = spanish
        self.english = english
        self.social_studies = social_studies
        self.science = science

def students_export_csv(write_path,student_data):
    if not student_data:
            print("There are no students to export.")
            return
    
    with open(write_path,'w', encoding='utf-8', newline='' ) as file:
            export_data = []
            for student in student_data:
                student_row = {
                    "full_name": student.full_name,
                    "classroom": student.classroom,
                    "spanish": student.spanish,
                    "english": student.english,
                    "social_studies": student.social_studies,
                    "science": student.science
                }

                export_data.append(student_row)
            headers = export_data[0].keys()
            writer = csv.DictWriter(file, fieldnames=headers, delimiter =',' )
            writer.writeheader()
            writer.writerows(export_data)



def students_import_csv(read_path):
    try:
        with open(read_path,'r', encoding='utf-8', newline='' ) as file:
            reader = csv.reader(file)
            headers = next(reader)
            students = []
            for row in reader:
                student_data = dict(zip(headers, row))
                full_name = student_data["full_name"]
                classroom = student_data["classroom"]
                grades = {
                    "spanish": float (student_data["spanish"]),
                    "english": float (student_data["english"]),
                    "social_studies": float (student_data["social_studies"]),
                    "science": float (student_data["science"])
                    }

                students.append(Student(full_name, 
                                classroom, 
                                grades['spanish'],
                                grades['english'],
                                grades['social_studies'],
                                grades['science']
                                ))
            return students

    except FileNotFoundError:
        print("The CSV file does not exist.")
        return[]


