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


# comment para que pueda hacer el pull request
