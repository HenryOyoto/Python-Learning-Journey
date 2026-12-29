class Student:
    def __init__(self, name, unit, course, school):
        self.name = name
        self.unit = unit
        self.course = course
        self.school = school

    def get_details(self):
        return f"{self.name} studies {self.course} at {self.school} university and is taking {self.unit}"


def main():
        name = input("Enter Your Name: ")
        unit = input("Enter Your Unit: ")
        course = input("Enter Your Course: ")
        school = input("Enter Your University: ")

        student = Student(name, unit, course, school)
        print(student.get_details())

if __name__ == "__main__":
    main()

