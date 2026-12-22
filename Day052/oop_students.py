class Student:
    def __init__(self, name, school, house):
        self.name = name
        self.school = school
        self.house = house

def main():
    student = get_student()
    print(f"{student.name} studies at {student.school} and lives in {student.house}")

def get_student():
    name = input("Name: ")
    school = input("School: ")
    house = input("House: ")
    student = Student(name, school, house)
    return student

if __name__ == "__main__":
    main()

