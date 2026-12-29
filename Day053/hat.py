import random


class Hat:
    houses = ["Penny", "Alpha House", "KK Towers", "Pennynsula"]

    @classmethod
    def sort(cls, name):
        print(f"{name} is in {random.choice(cls.houses)}")


Hat.sort("Jacob")
