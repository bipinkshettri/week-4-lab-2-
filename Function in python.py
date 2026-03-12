registration_counter=50000
def student_registration():
    global registration_counter
    registration_id=registration_counter
    registration_counter+=1
    date=input("Enter the registration date(dd/mm/yyyy):")
    student_id=input("Enter the student ID:")
    student_name=input("Enter the student Name:")
    Course_name=input("Enter the course Name:")
    print("\n---Printing student Registration Information---")
    print(f"Date: {date}")
    print(f"Student ID: {student_id}")
    print(f"Student Name: {student_name}")
    print(f"Course Name:{Course_name}")
    print(f"Registration ID:{registration_id}")
student_registration()

