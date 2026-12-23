class Student:
    def __init__(self, name, school, house):
        if not name:
            raise ValueError("Missing Name! ")

        if house not in ["Penny", "Pennynsula", "KK Towers", "Alpha House"]:
            raise ValueError("Invalid House")
        
        self.name = name
        self.school = school
        self.house = house

    def __str__(self):
        f"{self.name} studies at {self.school} and lives in {self.house}"

    # Getter
    def house(self):
        return self.house

    # Setter
    def house(self, house):
        self.house = house

    

def main():
    student = get_student()
    print(f"{student.name} studies at {student.school} and lives in {student.house}")

def get_student():
    while True:
        name = input("Name: ")
        school = input("School: ")
        house = input("House: ")

        try:
            student = Student(name, school, house)
            return student
        
        except ValueError as e:
            print(e)

if __name__ == "__main__":
    main()

