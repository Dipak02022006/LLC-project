import json

students = {}

# Save data
def save_data():
    with open("grades.json", "w") as file:
        json.dump(students, file)

# Load data
def load_data():
    global students
    try:
        with open("grades.json", "r") as file:
            students = json.load(file)
    except:
        students = {}

# Add student marks
def add_student():
    name = input("Enter student name: ")
    subjects = int(input("Enter number of subjects: "))
    marks = []

    for i in range(subjects):
        m = float(input(f"Enter marks for subject {i+1}: "))
        marks.append(m)

    students[name] = marks
    print("Student added successfully!")

# Calculate result
def calculate_result(name):
    marks = students[name]
    avg = sum(marks) / len(marks)

    # Grade
    if avg >= 90:
        grade = "A"
    elif avg >= 75:
        grade = "B"
    elif avg >= 60:
        grade = "C"
    elif avg >= 40:
        grade = "D"
    else:
        grade = "F"

    status = "Pass" if avg >= 40 else "Fail"

    print(f"\nName: {name}")
    print(f"Marks: {marks}")
    print(f"Average: {avg:.2f}")
    print(f"Grade: {grade}")
    print(f"Status: {status}")
    print(f"Highest: {max(marks)}")
    print(f"Lowest: {min(marks)}")

    # Creative Feature: Suggestions
    if avg < 60:
        print("Suggestion: Focus more on weak subjects.")
    else:
        print("Good performance! Keep it up.")

# View all students
def view_students():
    if not students:
        print("No data available.")
        return
    for name in students:
        calculate_result(name)

# Menu
def main():
    load_data()
    while True:
        print("\n--- Student Grade Calculator ---")
        print("1. Add Student Marks")
        print("2. View Results")
        print("3. Save & Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            save_data()
            print("Data saved. Exiting...")
            break
        else:
            print("Invalid choice")

main()
