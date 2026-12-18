
# Project 01: Interactive Calculator & Unit Converter
# InternCircle - Python Programming

# Conversion factors
CONVERSIONS = {
    "km_to_miles": 0.621371,
    "kg_to_pounds": 2.20462
}


# Read a valid number from the user
def read_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input! Please enter a valid number.")


# Addition
def add(a, b):
    return a + b


# Subtraction
def subtract(a, b):
    return a - b


# Multiplication
def multiply(a, b):
    return a * b


# Division
def divide(a, b):
    if b == 0:
        return "Cannot divide by zero."
    return a / b


# Kilometers to miles
def km_to_miles(km):
    return km * CONVERSIONS["km_to_miles"]


# Celsius to Fahrenheit
def celsius_to_fahrenheit(celsius):
    return celsius * 9 / 5 + 32


# Kilograms to pounds
def kg_to_pounds(kg):
    return kg * CONVERSIONS["kg_to_pounds"]


# Unit conversion menu
def unit_converter():
    while True:
        print("\n--- UNIT CONVERTER ---")
        print("1. Kilometers to Miles")
        print("2. Celsius to Fahrenheit")
        print("3. Kilograms to Pounds")
        print("4. Back to Main Menu")

        choice = input("Choose conversion: ").strip()

        if choice == "1":
            km = read_number("Enter kilometers: ")
            print("Miles:", round(km_to_miles(km), 2))

        elif choice == "2":
            celsius = read_number("Enter Celsius: ")
            print("Fahrenheit:", round(celsius_to_fahrenheit(celsius), 2))

        elif choice == "3":
            kg = read_number("Enter kilograms: ")
            print("Pounds:", round(kg_to_pounds(kg), 2))

        elif choice == "4":
            break

        else:
            print("Please choose between 1 and 4.")


# Main program
def main():
    while True:
        print("\n================================")
        print("   INTERACTIVE CALCULATOR")
        print("       & UNIT CONVERTER")
        print("================================")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Unit Converter")
        print("6. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "6":
            print("Thank you for using the calculator!")
            break

        elif choice in ("1", "2", "3", "4"):
            a = read_number("Enter first number: ")
            b = read_number("Enter second number: ")

            if choice == "1":
                print("Result:", add(a, b))

            elif choice == "2":
                print("Result:", subtract(a, b))

            elif choice == "3":
                print("Result:", multiply(a, b))

            elif choice == "4":
                print("Result:", divide(a, b))

        elif choice == "5":
            unit_converter()

        else:
            print("Invalid choice! Please select 1 to 6.")


# Start the program
if __name__ == "__main__":
    main()
