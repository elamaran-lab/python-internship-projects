def get_valid_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a numeric value.")

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return None
    return a / b

def km_to_miles(km):
    return km * 0.621371

def celsius_to_fahrenheit(celsius):
    return (celsius * 9 / 5) + 32

def inr_to_usd(inr, rate=0.012):
    return inr * rate

def handle_arithmetic():
    print("\n--- Basic Arithmetic ---")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    choice = input("Choose operation (1-4): ").strip()

    if choice not in {"1", "2", "3", "4"}:
        print("Invalid arithmetic choice.")
        return

    num1 = get_valid_number("Enter first number: ")
    num2 = get_valid_number("Enter second number: ")

    if choice == "1":
        print(f"Result: {num1} + {num2} = {add(num1, num2):.2f}")
    elif choice == "2":
        print(f"Result: {num1} - {num2} = {subtract(num1, num2):.2f}")
    elif choice == "3":
        print(f"Result: {num1} * {num2} = {multiply(num1, num2):.2f}")
    elif choice == "4":
        result = divide(num1, num2)
        if result is None:
            print("Error: Cannot divide by zero.")
        else:
            print(f"Result: {num1} / {num2} = {result:.2f}")

def handle_conversions():
    print("\n--- Unit & Currency Conversions ---")
    print("1. Kilometers to Miles")
    print("2. Celsius to Fahrenheit")
    print("3. INR to USD (1 INR = 0.012 USD)")
    choice = input("Choose conversion (1-3): ").strip()

    if choice == "1":
        km = get_valid_number("Enter distance in km: ")
        print(f"{km} km = {km_to_miles(km):.2f} miles")
    elif choice == "2":
        c = get_valid_number("Enter temperature in Celsius: ")
        print(f"{c}°C = {celsius_to_fahrenheit(c):.2f}°F")
    elif choice == "3":
        inr = get_valid_number("Enter amount in INR: ")
        print(f"₹{inr:.2f} = ${inr_to_usd(inr):.2f} USD")
    else:
        print("Invalid conversion choice.")

def main():
    while True:
        print("\n=== Interactive Calculator & Unit Converter ===")
        print("1. Basic Arithmetic (+, -, *, /)")
        print("2. Unit & Currency Converter")
        print("3. Quit")
        option = input("Select an option (1-3): ").strip()

        if option == "1":
            handle_arithmetic()
        elif option == "2":
            handle_conversions()
        elif option == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please choose 1, 2, or 3.")

if __name__ == "__main__":
    main()
