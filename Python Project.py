1

import json
import os


students = {}

def add_student(student_id, name):
    student_id = student_id.strip().upper()  
    if student_id not in students:
        students[student_id] = {"name": name.strip(), "grades": {}}
        print(f"Student {name} added successfully.")
    else:
        print("Student ID already exists.")

def update_grade(student_id, subject, grade):
    student_id = student_id.strip().upper()
    subject = subject.strip().lower()  
    
    if student_id in students:
        if 0.0 <= grade <= 4.0:
            students[student_id]["grades"][subject] = grade
            print(f"Grade updated for {students[student_id]['name']} in {subject}.")
        else:
            print("Error: Grade must be between 0.0 and 4.0.")
    else:
        print("Student not found.")

def calculate_gpa(student_id):
    student_id = student_id.strip().upper()
    if student_id in students and students[student_id]["grades"]:
        grades = students[student_id]["grades"].values()
        gpa = sum(grades) / len(grades)
        return round(gpa, 2)
    else:
        return None

def get_student_report(student_id):
    student_id = student_id.strip().upper()
    if student_id in students:
        student = students[student_id]
        print(f"\nReport for {student['name']} (ID: {student_id})")
        if student["grades"]:
            for subject, grade in student["grades"].items():
                print(f"  {subject.title()}: {grade}")
            gpa = calculate_gpa(student_id)
            print(f"  GPA: {gpa}")
            
            if gpa >= 3.5:
                print("  Performance: Excellent!")
            elif gpa >= 2.5:
                print("  Performance: Good")
            elif gpa >= 2.0:
                print("  Performance: Satisfactory")
            else:
                print("  Performance: Needs Improvement")
        else:
            print("  No grades recorded yet.")
    else:
        print("Student not found.")

def flag_at_risk_students(threshold=2.0):
    print(f"\nStudents at Risk (GPA < {threshold}):")
    found = False
    for student_id, student in students.items():
        gpa = calculate_gpa(student_id)
        if gpa is not None and gpa < threshold:
            print(f"  {student['name']} (ID: {student_id}) - GPA: {gpa}")
            found = True
    if not found:
        print("  No at-risk students found.")

def save_data():
    with open("student_data.json", "w") as f:
        json.dump(students, f)
    print("Data saved successfully.")

def load_data():
    global students
    if os.path.exists("student_data.json"):
        with open("student_data.json", "r") as f:
            students = json.load(f)
        print("Data loaded successfully.")
    else:
        print("No saved data found.")

def display_all_students():
    print("\nAll Students:")
    if students:
        for student_id, student in students.items():
            gpa = calculate_gpa(student_id)
            gpa_display = f"{gpa}" if gpa is not None else "No grades"
            print(f"  {student['name']} (ID: {student_id}) - GPA: {gpa_display}")
    else:
        print("  No students in the system.")

def main_menu():
    load_data()  
    
    while True:
        print("\n--- Student Grade Tracker ---")
        print("1. Add Student")
        print("2. Update Grade")
        print("3. Get Student Report")
        print("4. Show At-Risk Students")
        print("5. Display All Students")
        print("6. Save Data")
        print("7. Exit")
        
        choice = input("Enter choice: ")
        
        if choice == "1":
            sid = input("Enter Student ID: ")
            name = input("Enter Student Name: ")
            add_student(sid, name)
        
        elif choice == "2":
            sid = input("Enter Student ID: ")
            subject = input("Enter Subject: ")
            try:
                grade = float(input("Enter Grade (0-4): "))
                update_grade(sid, subject, grade)
            except ValueError:
                print("Invalid grade. Must be a number.")
        
        elif choice == "3":
            sid = input("Enter Student ID: ")
            get_student_report(sid)
        
        elif choice == "4":
            try:
                threshold_input = input("Enter GPA threshold (default 2.0): ")
                threshold = float(threshold_input) if threshold_input else 2.0
                flag_at_risk_students(threshold)
            except ValueError:
                print("Invalid input. Using default threshold 2.0.")
                flag_at_risk_students()
        
        elif choice == "5":
            display_all_students()
            
        elif choice == "6":
            save_data()
        
        elif choice == "7":
            save = input("Save data before exiting? (y/n): ").lower()
            if save == 'y':
                save_data()
            print("Exiting program. Goodbye!")
            break
        
        else:
            print("Invalid choice, try again.")

if __name__ == "__main__":
    main_menu()