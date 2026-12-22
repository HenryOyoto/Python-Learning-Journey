def main():
    number1 = int(input("Enter the First Number:  "))
    operation = input("Enter Operation i.e '+', '-', '*', '/': \n ")
    number2 = int(input("Enter the Second Number:  "))
    
    if operation == "+":
        print(f"Total: {addition(number1, number2)}")
    elif operation == "-":
        print(f"Total: {subtraction(number1, number2)}")
    elif operation == "*":
        print(f"Total: {multiplication(number1, number2)}")
    elif operation == "/":
        print(f"Total: {division(number1, number2)}")
    else:
        print("Unknown Error Occured")

def addition(number1, number2):
    return number1 + number2


def subtraction(number1, number2):
    return number1 - number2


def multiplication(number1, number2):
    return number1 * number2


def division(number1, number2):
    return number1 / number2

if __name__ == "__main__":
    main()