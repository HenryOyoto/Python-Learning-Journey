# This is the code in vault.py but this time we use operator overloading for adding. i.e (+)

class Vault:
    def __init__(self, galleons=0, sickles=0, knuts=0):
        self.galleons = galleons
        self.sickles = sickles
        self.knuts = knuts

    def __str__(self):
        return f"{self.galleons} Galleons, {self.sickles} Sickles, {self.knuts} Knuts"

    # Operator Overloading
    def __add__(self, other):
        galleons = self.galleons + other.galleons
        sickles = self.sickles + other.sickles
        knuts = self.knuts + other.knuts

        return Vault(galleons, sickles, knuts)


potter = Vault(100, 50, 25)
print(f"Potter: {potter}")

weasly = Vault(75, 35, 15)
print(f"Weasly: {weasly}")

# Operator Overloading is Called here from the one above
total = potter + weasly
print(f"Total: {total}")
