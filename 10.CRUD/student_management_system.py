# Student Management System

# System Info -> READ ONLY (Tuple)
SYSTEM_INFO = ("Student Management System", "1.0")

# Admin Info -> READ ONLY (Tuple)
ADMIN_INFO = ("9999999999","admin@digital.com")

# Display System Info 
print("#" * 50)
print(f"{" " * 5} Welcome to {SYSTEM_INFO[0]}")
print(f"{" " * 5} Software Name Is {SYSTEM_INFO[1]} - {SYSTEM_INFO[-1]}")
print("#" * 50)

# Implement Core Functionalities (CRUD)
# Add Student -> ID, Name, Scores & SKills 
# Student Data Representation

# STUDENTS_DATA = {
#     "101":{
#         "name": "Ravi",
#         "scores": [90,80,80,70],
#         "skills": {"python","ai"}
#     },
#     "102":{
#         "name": "John",
#         "scores": [90,80],
#         "skills": {"java","sql"}
#     }
# }


# students dictionary is where we will store students data
STUDENTS_DATA = {}

# Build Menu System For CRUD Operations 
while True:
    print("=" * 30)
    print("Choose An Option: ")
    print("=" * 30)
    
    print("1 - Create Student")
    print("2 - Update Student")
    print("3 - Delete Student")
    print("4 - Read Student")
    print("5 - Exit Application")

    CHOICE = input("Enter Your Choice (1-5): ")

    if CHOICE == "1":
        # Create Student 
        print("=" * 30)
        print(f"{" " * 5} Adding Student")
        print("=" * 30)

        student_id = input("Enter Student ID : ")
        if(student_id in STUDENTS_DATA):
            print("OOPS! Student ID Already Exists!!!!")
        else:
            NAME = input("Enter Student FullName : ").title()
            SCORES = []
            while True:
                score_input = input("Enter Score or type done: ")
                if(score_input == "done"):
                    break
                if score_input.isdigit():
                    score_input = int(score_input)
                    if 0 <= score_input <= 100:
                        SCORES.append(score_input)
                    else:
                        print("Invalid Score, Score Should be (0-100)")
                else:
                    print("Invalid Score, Only Digits Allowed")

            SKILLS = set()

            while True:
                skill_input = input("Enter Skill or type done: ")
                if skill_input == "done":
                    break
                else:
                    SKILLS.add(skill_input)

            print(STUDENTS_DATA) # Before Adding

            print("========== Student Added ==========")
            STUDENTS_DATA[student_id] = {
                "name": NAME,
                "scores": SCORES,
                "skills": SKILLS
            }
            print(STUDENTS_DATA) # After Adding

    elif CHOICE == "2":
        # Updating Student 
        print("=" * 30)
        print("     Updating Student")
        print("=" * 30)

        if(len(STUDENTS_DATA) == 0):
            print("OOPS!!! No Students Found, Please Add Student First")

        student_id = input("Enter updating student id: ")
        if(student_id in STUDENTS_DATA):
            name = input(f"Enter update name of {student_id} : ").title()
            STUDENTS_DATA[student_id]['name']= name
            print("=" * 30)
            print("Student Details Updated")
            print("=" * 30)
        else:
            print("OOPS!!! Student ID Doesn't Exist")

        print(STUDENTS_DATA) # After Updating
        
    elif CHOICE == "3":
        # Deleting Student 
        print("=" * 30)
        print("     Deleting Student")
        print("=" * 30)

        if(len(STUDENTS_DATA) == 0):
            print("OOPS!!! No Students Found")

        student_id = input("Enter deleting student id : ")
        if(student_id in STUDENTS_DATA):
            confirm = input(f"Are you sure? deleting student id of {student_id}, Enter Yes/No : ")
            if(confirm == "Yes"):
                STUDENTS_DATA.pop(student_id)
                print("=" * 30)
                print("Student Record Deleted")
                print("=" * 30)
            else:
               print(f"Ok, Student Record is not delete of {student_id}") 
        else:
            print("OOPS!!! Student ID Doesn't Exist")
        
        print(STUDENTS_DATA) # After Deleting 

    elif CHOICE == "4":
        # Reading Student 
        print("=" * 30)
        print("     Reading Student")
        print("=" * 30)

        if(len(STUDENTS_DATA) == 0):
            print("OOPS!!! No Students Found")

        student_id = input("Enter reading student id : ")
        if(student_id in STUDENTS_DATA):
            # fetch student details 
            student = STUDENTS_DATA[student_id]

            NAME = student['name']
            SCORES = student['scores']
            SKILLS = student['skills']
            # Average Score 
            total_score = 0
            count_scores = 0 # len(SCORES)
            average_score = 0
            high_score = SCORES[0]
            low_score = SCORES[0]
            skills_count = len(SKILLS);

            for score in SCORES:
                total_score += score
                count_scores += 1
                if score > high_score:
                    high_score = score
                if score < low_score:
                    low_score = score

            average_score = total_score / count_scores

                    # Displaying All Details 
            print("=" * 30)
            print("     Student Details")
            print("=" * 30)
            print(f"ID: {student_id}")
            print(f"Name: {NAME}")
            print(f"All Scores: {SCORES}")
            print(f"Average Score: {average_score}")
            print(f"Highest Score: {high_score}")
            print(f"Lowest Score: {low_score}")
            print(f"All Skills: {SKILLS}")
            print(f"Skills Count: {skills_count}")
            
        else:
            print("=" * 30)
            print("OOPS!!! Student ID Doesn't Exist")
            print("=" * 30)

    elif CHOICE == "5":
        # Exit Application 
        print("=" * 30)
        print("     Exiting Application")
        print("=" * 30)

        # Display Admin Info 
        print("=" * 50)
        print(f"        Admin Contact Number {ADMIN_INFO[0]}")
        print(f"        Admin Email ID {ADMIN_INFO[1]}")
        print("=" * 50)
        break
        
    else:
        # Invalid Option
        print("=" * 60)
        print("     Invalid Option Selected, Only Select (1-5)")
        print("=" * 60) 
