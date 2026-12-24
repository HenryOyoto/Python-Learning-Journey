class Student:
    def __init__(self, name, regno, course, year):
        self.name = name
        self.regno = regno
        self.course = course
        self.year = year
        self.units = {}

    @classmethod
    def get_student(cls):
        fields = ["name", "regno", "course", "year"]
        details = {}

        for field in fields:
            details[field] = input(f"Enter your {field}: ")

        details["year"] = int(details["year"])

        return cls(**details)

    def get_units(self):
        for i in range(1, 9):
            print(f"\nUnit {i}")

            name = input("Enter unit name: ")

            while True:
                try:
                    mark = float(input("Enter mark: "))

                    if 0 <= mark <= 100:
                        break

                    print("Mark must be between 0 and 100.")

                except ValueError:
                    print("Please enter a valid number.")

            self.units[name] = mark

    def calculate_grade(self, mark):
        if mark >= 70:
            return "A", 4.0

        elif mark >= 60:
            return "B", 3.0

        elif mark >= 50:
            return "C", 2.0

        elif mark >= 40:
            return "D", 1.0

        else:
            return "F", 0.0

    def calculate_gpa(self):
        total_points = 0

        for mark in self.units.values():
            grade, points = self.calculate_grade(mark)
            total_points += points

        return total_points / len(self.units)

    def display_report(self):
        print("\n" + "=" * 60)
        print("                  STUDENT ACADEMIC REPORT")
        print("=" * 60)

        print(f"Name       : {self.name}")
        print(f"Reg No     : {self.regno}")
        print(f"Course     : {self.course}")
        print(f"Year       : {self.year}")

        print("-" * 60)

        print(f"{'Unit':<28}{'Mark':<10}{'Grade':<10}{'Points':<10}")

        print("-" * 60)

        for unit, mark in self.units.items():
            grade, points = self.calculate_grade(mark)

            print(f"{unit:<28}{mark:<10.1f}{grade:<10}{points:<10.1f}")

        print("-" * 60)

        print(f"Overall GPA: {self.calculate_gpa():.2f} / 4.00")

        print("=" * 60)


def main():
    student = Student.get_student()
    student.get_units()
    student.display_report()


if __name__ == "__main__":
    main()