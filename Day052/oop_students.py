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
        return f"{self.name} studies at {self.school} and lives in {self.house}"

    @property
    def house(self):
        return self._house

    @house.setter
    def house(self, house):
        if house not in ["Penny", "Alpha House", "Cozy Bay", "KK Towers"]:
            raise ValueError("Invalid House")
        self._house = house

    

def main():
    student = get_student()
    print(student)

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

