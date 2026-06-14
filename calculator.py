import math


class Calculator:
    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        if b == 0:
            raise ValueError("Cannot divide by zero")
        return a / b

    def power(self, base, exponent):
        return base ** exponent

    def sqrt(self, x):
        if x < 0:
            raise ValueError("Square root of negative number")
        return math.sqrt(x)

    def sin(self, x, degrees=False):
        return math.sin(math.radians(x) if degrees else x)

    def cos(self, x, degrees=False):
        return math.cos(math.radians(x) if degrees else x)

    def tan(self, x, degrees=False):
        return math.tan(math.radians(x) if degrees else x)

    def log(self, x, base=10):
        if x <= 0:
            raise ValueError("Logarithm requires a positive number")
        return math.log(x, base)

    def ln(self, x):
        if x <= 0:
            raise ValueError("Natural log requires a positive number")
        return math.log(x)

    def factorial(self, n):
        if n < 0 or n != int(n):
            raise ValueError("Factorial requires a non-negative integer")
        return math.factorial(int(n))


def run_calculator():
    calc = Calculator()
    use_degrees = False

    print("Scientific Calculator")
    print("=" * 40)
    print("1. Add          2. Subtract")
    print("3. Multiply     4. Divide")
    print("5. Power        6. Square root")
    print("7. sin          8. cos          9. tan")
    print("10. log         11. ln          12. factorial")
    print("13. Toggle DEG/RAD (current: RAD)")
    print("0. Exit")
    print("=" * 40)

    while True:
        choice = input("\nEnter choice (0-13): ").strip()

        if choice == "0":
            print("Goodbye!")
            break

        if choice == "13":
            use_degrees = not use_degrees
            mode = "DEG" if use_degrees else "RAD"
            print(f"Angle mode: {mode}")
            continue

        try:
            if choice in {"1", "2", "3", "4", "5"}:
                a = float(input("First number: "))
                b = float(input("Second number: "))
                ops = {
                    "1": calc.add,
                    "2": calc.subtract,
                    "3": calc.multiply,
                    "4": calc.divide,
                    "5": calc.power,
                }
                result = ops[choice](a, b)

            elif choice == "6":
                x = float(input("Number: "))
                result = calc.sqrt(x)

            elif choice in {"7", "8", "9"}:
                x = float(input("Angle: "))
                trig = {"7": calc.sin, "8": calc.cos, "9": calc.tan}
                result = trig[choice](x, degrees=use_degrees)

            elif choice == "10":
                x = float(input("Number: "))
                base = input("Base (default 10): ").strip()
                result = calc.log(x, float(base) if base else 10)

            elif choice == "11":
                x = float(input("Number: "))
                result = calc.ln(x)

            elif choice == "12":
                n = int(input("Integer: "))
                result = calc.factorial(n)

            else:
                print("Invalid choice. Try again.")
                continue

            print(f"Result: {result}")

        except ValueError as e:
            print(f"Error: {e}")


if __name__ == "__main__":
    run_calculator()
