def addition(a, b):
    return a + b

def subtraction(a, b):
    return a - b

def multiplication(a, b):
    return a * b

def division(a, b):
    if b == 0:
        return "Division by zero is not possible."
    else:
        return a / b

def basic_calculator():
    print("Welcome to the basic maths calculator!")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")

    while True:
        choice = input("Please enter your choice: (1/2/3/4)")
        if choice in ["1", "2", "3", "4"]:
            number1 = float(input("Please enter your first number:"))
            number2 = float(input("Please enter your second number:"))

            if choice == "1":
                print(f"Addition of {number1} and {number2} is: {addition(number1, number2)}.")
            elif choice == "2":
                print(f"Subtraction of {number1} and {number2} is: {subtraction(number1, number2)}.")
            elif choice == "3":
                print(f"Multiplication of {number1} and {number2} is: {multiplication(number1, number2)}.")
            elif choice == "4":
                print(f"Division of {number1} and {number2} is: {division(number1, number2)}.")
            else:
                print("Invalid choice.")

        else:
            print("Please enter a valid choice and try again.")

        next_calculation = input("Do you want to continue? (y/n)")
        if next_calculation.lower() != "y":
            print("Thank you for using this maths calculator!")
            break

basic_calculator()
