class Wizard:
    def __init__(self, name, house):
        self.name = name
        self.house = house
        if not name:
            raise ValueError("Missing Name! ")
        if not house:
            raise ValueError("Missing House! ")


class Student(Wizard):
    def __init__(self, name, house, course):
        super().__init__(name, house)
        self.course = course

    @classmethod
    def get(cls):
        name = input("Enter Your Name: ")
        house = input("Enter House You Live In: ")
        course = input("Enter Your Course: ")

        return cls(name, house, course)

    def __str__(self):
        return f"{self.name} is a student who lives in {self.house} and is studying {self.course}"


class Professor(Wizard):
    def __init__(self, name, house, subject):
        super().__init__(name, house)
        self.subject = subject

    @classmethod
    def get(cls):
        name = input("Enter Your Name: ")
        house = input("Enter House You Live In: ")
        subject = input("Enter Subject You Teach: ")

        return cls(name, house, subject)

    def __str__(self):
        return f"{self.name} is a professor who lives in {self.house} and teaches {self.subject}"


def main():
    role = input("Are you a Professor or a Student? ").strip().lower()

    try:
        if role == "student":
            person = Student.get()

        elif role == "professor":
            person = Professor.get()
        else:
            raise ValueError("Am not sure whether your are Professor or Student")

        print(person)

    except ValueError as e:
        print(e)


if __name__ == "__main__":
    main()
