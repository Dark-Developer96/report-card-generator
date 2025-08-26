import os
import json

file = "records.json"
sc_subjects = [
    "English Literature",
    "English Language",
    "Hindi",
    "History",
    "Geography",
    "Chemistry",
    "Physics",
    "Biology",
    "Computer",
]
com_subjects = [
    "English Literature",
    "English Language",
    "Hindi",
    "History",
    "Geography",
    "Accounting",
    "Business Studies",
    "Economics",
    "Computer",
]
records = {}
if not os.path.exists(file):
    with open(file, "w") as f:
        json.dump(records, f, indent=4)
else:
    with open(file, "r") as f:
        records = json.load(f)


class Student:
    def update(self):
        with open(file, "w") as f:
            json.dump(records, f, indent=4)

    @staticmethod
    def percent_calculator(x: dict, p):
        ob_total = 0
        for key, value in x.items():
            ob_total += value
        percent = (ob_total / 900) * 100
        if p == "y":
            return ob_total
        else:
            return percent

    def __init__(self, student, roll, section):
        self.name = student
        self.roll = roll
        self.section = section
        self.marks = {}

    def add(self):
        if self.section == "A":
            for subjects in sc_subjects:
                mark = int(input(f"Enter the marks for {subjects}:\n"))
                if 0 <= mark <= 100:
                    self.marks[subjects] = mark
                else:
                    print("Enter a valid mark")
            self.marks["Percent"] = Student.percent_calculator(self.marks, "e")
            self.marks["Total"] = (
                Student.percent_calculator(self.marks, "y") - self.marks["Percent"]
            )
            records[(self.name, self.roll, self.section)] = self.marks
        elif self.section == "B":
            for subjects in com_subjects:
                mark = int(input(f"Enter the marks for {subjects}:\n"))
                if 0 <= mark <= 100:
                    self.marks[subjects] = mark
                else:
                    print("Enter a valid mark")
            self.marks["Percent"] = Student.percent_calculator(self.marks, "e")
            self.marks["Total"] = (
                Student.percent_calculator(self.marks, "y") - self.marks["Percent"]
            )
            records[(self.name, self.roll, self.section)] = self.marks
        self.update()

    def display(self):
        global records
        for key in records:
            if key[2] == "A":
                print(
                    "Roll No  |  Name   |  E.Lit  | E.Lang  |  Hindi  |  Hist.  |  Geog.  |  Chem.  |  Phy.   |  Bio.   |  Comp.  |"
                )
            else:
                print(
                    "Roll No  |  Name   | E.Lit | E.Lang | Hindi | Hist. | Geog. | Accounts | B.St. | Eco. | Comp."
                )
            print(f"{str(key[1]).center(9)}|{str(key[0]).center(9)}|", end="")
            for subjects_marks in records[key]:
                x = records[key][subjects_marks]
                print(str(x).center(8), "|", end="")
            print()

    def search(self):
        srch = input("Enter Correct Name or Roll Number:\n")
        if srch.isdigit():
            for key in records:
                if key[1] == int(srch):
                    print("-------Report Card-------")
                    print(f"Roll No : {key[1]}")
                    print(f"Name : {key[0]}")
                    for subjects in records[key]:
                        if subjects != "Total" and subjects != "Percent":
                            print(f"{subjects} : {records[key][subjects]}")

                    print(f"Total: {int(records[key]["Total"])}")
                    print(f"Percentage: {int(records[key]["Percent"])}%")
        if srch.isalpha():
            for key in records:
                if key[0].strip().lower() == srch.strip().lower():
                    print("-------Report Card-------")
                    print(f"Roll No : {key[1]}")
                    print(f"Name : {key[0]}")
                    for subjects in records[key]:
                        if subjects != "Total" and subjects != "Percent":
                            print(f"{subjects} : {records[key][subjects]}")
                    print(f"Total: {int(records[key]["Total"])}")
                    print(f"Percentage: {int(records[key]["Percent"])}%")

    def topper(self):
        max1 = 0
        top = []
        for key in records:
            if records[key]["Percent"] >= max1 and records[key]["Percent"] != 0:
                max1 = records[key]["Percent"]
                top.append(key[0])
        if top:
            print("The Name of The topper(s):")
            for i in top:
                print(i)

    def sub_topper(self):
        max1 = 0
        l = []
        x = input("Enter the subject:\n")
        for key in records:
            for subjects in records[key]:
                if subjects.replace(" ", "").lower() == x.replace(" ", "").lower():
                    if records[key][subjects] > max1 and records[key][subjects] != 0:
                        l.append(key[0])
                        x = subjects
        if l:
            print(f"The name of the topper in {x} is :")
            for i in l:
                print(i)


def main():
    while True:
        print("\n--- STUDENT RECORD SYSTEM ---")
        print("1. Add Student Record")
        print("2. Display All Records")
        print("3. Search Student")
        print("4. Show Topper(s)")
        print("5. Subject-wise Topper")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ")

        if choice == "1":
            name = input("Enter Student Name: ")
            roll = int(input("Enter Roll Number: "))
            section = (
                input("Enter Section (A for Science, B for Commerce): ").strip().upper()
            )
            if section not in ["A", "B"]:
                print("Invalid section. Try again.")
                continue
            s = Student(name, roll, section)
            s.add()

        elif choice == "2":
            s = Student("", 0, "")  # dummy object to call method
            s.display()

        elif choice == "3":
            s = Student("", 0, "")
            s.search()

        elif choice == "4":
            s = Student("", 0, "")
            s.topper()

        elif choice == "5":
            s = Student("", 0, "")
            s.sub_topper()

        elif choice == "6":
            print("Exiting the system. Goodbye!")
            break

        else:
            print("Invalid choice. Please enter a number from 1 to 6.")


if __name__ == "__main__":
    main()
