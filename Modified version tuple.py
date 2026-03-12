registration_counter=50000
def student_registration():
    global registration_counter
    reg_id=registration_counter
    registration_counter+=1
    date=input("Enter the registration date(dd/mm/yyyy)")
    student_id=input("Enter the Student ID:")
    student_name=input("Enter the Student Name:")
    course_name=input("Enter the Course Name:")
    return date, student_id, student_name, course_name, reg_id
reg_date, s_id, s_name, c_name, r_id=student_registration()
print("\n---Registration Details (Printed Outside Function)---")
print(f"Date: {reg_date}")
print(f"Student Id:{s_id}")
print(f"Student Name: {s_name}")
print(f"Course: {c_name}")
print(f"Unique Registration ID: {r_id}")
