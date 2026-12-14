
# SCHOOL MANAGEMENT SYSTEM

class Student:

    def __init__(self, student_id, name, age, standard, marks):
        self.student_id = student_id
        self.name = name
        self.age = age
        self.standard = standard
        self.marks = marks

    def calculate_total(self):
        return sum(self.marks)

    def calculate_percentage(self):
        return self.calculate_total() / len(self.marks)

    def calculate_grade(self):
        percentage = self.calculate_percentage()

        if percentage >= 90:
            return "A+"
        elif percentage >= 80:
            return "A"
        elif percentage >= 70:
            return "B"
        elif percentage >= 60:
            return "C"
        elif percentage >= 40:
            return "D"
        else:
            return "Fail"

    def display_details(self):
        print("\n---------- STUDENT DETAILS ----------")
        print("Student ID:", self.student_id)
        print("Name:", self.name)
        print("Age:", self.age)
        print("Class:", self.standard)
        print("Marks:", self.marks)
        print("Total Marks:", self.calculate_total())
        print("Percentage:", round(self.calculate_percentage(), 2), "%")
        print("Grade:", self.calculate_grade())
        print("-------------------------------------")


class SchoolManagementSystem:

    def __init__(self):
        self.students = {}

    # ADD STUDENT
    def add_student(self):

        print("\n------ ADD NEW STUDENT ------")

        student_id = input("Enter Student ID: ")

        if student_id in self.students:
            print("Student ID already exists!")
            return

        name = input("Enter Student Name: ")

        while True:
            try:
                age = int(input("Enter Age: "))
                if age > 0:
                    break
                else:
                    print("Age must be greater than zero.")
            except ValueError:
                print("Please enter a valid age.")

        standard = input("Enter Class: ")

        marks = []

        for i in range(1, 4):
            while True:
                try:
                    mark = float(input(f"Enter Subject {i} Marks: "))

                    if 0 <= mark <= 100:
                        marks.append(mark)
                        break
                    else:
                        print("Marks must be between 0 and 100.")

                except ValueError:
                    print("Please enter valid marks.")

        student = Student(student_id, name, age, standard, marks)

        self.students[student_id] = student

        print("\nStudent added successfully!")

    # VIEW ALL STUDENTS
    def view_students(self):

        print("\n------ ALL STUDENTS ------")

        if not self.students:
            print("No student records found.")
        else:
            for student in self.students.values():
                student.display_details()

    # SEARCH STUDENT
    def search_student(self):

        print("\n------ SEARCH STUDENT ------")

        student_id = input("Enter Student ID: ")

        if student_id in self.students:
            self.students[student_id].display_details()
        else:
            print("Student not found!")

    # UPDATE STUDENT
    def update_student(self):

        print("\n------ UPDATE STUDENT ------")

        student_id = input("Enter Student ID: ")

        if student_id in self.students:

            student = self.students[student_id]

            print("1. Update Name")
            print("2. Update Age")
            print("3. Update Class")

            choice = input("Enter your choice: ")

            if choice == "1":
                student.name = input("Enter New Name: ")
                print("Name updated successfully!")

            elif choice == "2":
                while True:
                    try:
                        age = int(input("Enter New Age: "))
                        if age > 0:
                            student.age = age
                            print("Age updated successfully!")
                            break
                        else:
                            print("Age must be greater than zero.")
                    except ValueError:
                        print("Enter a valid age.")

            elif choice == "3":
                student.standard = input("Enter New Class: ")
                print("Class updated successfully!")

            else:
                print("Invalid choice!")

        else:
            print("Student not found!")

    # DELETE STUDENT
    def delete_student(self):

        print("\n------ DELETE STUDENT ------")

        student_id = input("Enter Student ID: ")

        if student_id in self.students:

            confirm = input("Are you sure? (yes/no): ").lower()

            if confirm == "yes":
                del self.students[student_id]
                print("Student deleted successfully!")

            else:
                print("Deletion cancelled.")

        else:
            print("Student not found!")

    # MAIN MENU
    def main_menu(self):

        while True:

            print("\n================================")
            print("     SCHOOL MANAGEMENT SYSTEM")
            print("================================")
            print("1. Add New Student")
            print("2. View All Students")
            print("3. Search Student")
            print("4. Update Student Details")
            print("5. Delete Student")
            print("6. Exit")
            print("================================")

            choice = input("Enter Your Choice: ")

            if choice == "1":
                self.add_student()

            elif choice == "2":
                self.view_students()

            elif choice == "3":
                self.search_student()

            elif choice == "4":
                self.update_student()

            elif choice == "5":
                self.delete_student()

            elif choice == "6":
                print("\nThank you for using School Management System!")
                print("Exiting application...")
                break

            else:
                print("Invalid choice! Please try again.")


# CREATE OBJECT AND START APPLICATION

school = SchoolManagementSystem()

school.main_menu()
