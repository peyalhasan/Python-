

def read_text(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This field cannot be empty.")


def read_mark(prompt):
    while True:
        try:
            value = int(input(prompt))
        except ValueError:
            print("Enter a number only.")
            continue

        if 0 <= value <= 100:
            return value
        print("Enter a number from 0 to 100.")


def read_marks():
    marks = []
    while True:
        marks.append(read_mark("Enter your mark: "))

        choice = input("Add another? (y/n): ").strip().lower()
        while choice not in ("y", "n"):
            choice = input("Enter y or n: ").strip().lower()

        if choice == "n":
            return marks


def total_marks(marks):
    total = 0
    for i in marks:
        total+=i
    return total

def grade_calculate(avarage):

    if(avarage <= 100 and avarage >= 80):
        return "A+"
    elif(avarage >= 70 and avarage < 80):
        return 'A'
    elif(avarage >= 60 and avarage < 70):
        return "B"
    elif(avarage >= 50 and avarage < 60):
        return "C"
    elif(avarage >= 33 and avarage < 50):
        return "D"
    else:
        return 'F+'

def results(marks):

    return 'Fail' if any(i<33 for i in marks) else 'Pass'


def add_students(students):
    name = read_text("Enter your name: ").title()
    roll = read_text("Enter your roll: ")
    marks = read_marks()
    total = total_marks(marks)
    avarage = round(total / len(marks))
    result = results(marks)

    if(result == 'Fail'):
        grade = 'F'
    else:
        grade = grade_calculate(avarage)

    
    
    
    students.append(
        {
            'name': name,
            'roll': roll,
            'total': total,
            'avarage': avarage,
            'grade': grade,
            'result': result
        }
    )
    
    print("Student result added successfully.")

def view_results(students):
    if not students:
        print("No results found.")
        return

    for student in students:
        print("-" * 25)
        print("Name   :", student["name"])
        print("Roll   :", student["roll"])
        print("Total  :", student["total"])
        print("Average:", student["avarage"])
        print("Grade  :", student["grade"])
        print("Result :", student["result"])
    print("-" * 25)


def main():
    students = []

    while True:
        print("\n===== Student Result System =====")
        print("1. Add Student Result")
        print("2. View All Results")
        print("3. Exit")

        choice = input("Enter your choice (1-3): ").strip()

        if choice == "1":
            add_students(students)
        elif choice == "2":
            view_results(students)
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2 or 3.")

if __name__ == "__main__":
    main()