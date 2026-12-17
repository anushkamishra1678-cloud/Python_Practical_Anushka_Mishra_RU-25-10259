
# Name: Anushka Mishra
# ERP ID: RU-25-10259
# Unit: 2
# Question Number: 2.3

import math

history = []

class NegativeSqrtError(Exception):
    pass

while True:
    print("\n--- SCIENTIFIC CALCULATOR ---")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Power")
    print("6. Square Root")
    print("7. Logarithm")
    print("8. Trigonometry")
    print("9. Show History")
    print("10. Exit")

    try:
        choice = int(input("Enter choice: "))

        if choice == 10:
            print("Calculator Closed.")
            break

        if choice == 9:
            print("\n--- CALCULATION HISTORY ---")
            if history:
                for item in history:
                    print("Operation:", item[0], "| Result:", item[1])
            else:
                print("No calculations performed yet.")
            input("Press Enter to return to menu...")
            continue
        try:
            if choice == 6:
                a = float(input("Enter number: "))
            elif choice == 8:
                a = float(input("Enter angle in degrees: "))
            else:
                a = float(input("Enter first number: "))
                b = float(input("Enter second number: ")) if choice != 7 else None

            if choice == 1:
                result = a + b
            elif choice == 2:
                result = a - b
            elif choice == 3:
                result = a * b
            elif choice == 4:
                result = a / b
            elif choice == 5:
                result = math.pow(a, b)
            elif choice == 6:
                if a < 0:
                    raise NegativeSqrtError("Cannot find square root of negative number.")
                result = math.sqrt(a)
            elif choice == 7:
                result = math.log(a)
            elif choice == 8:
                print("1. Sin")
                print("2. Cos")
                print("3. Tan")
                op = int(input("Enter operation number: "))
                angle = math.radians(a)

                if op == 1:
                    result = math.sin(angle)
                elif op == 2:
                    result = math.cos(angle)
                elif op == 3:
                    result = math.tan(angle)
                else:
                    print("Invalid operation.")
                    continue
            else:
                print("Invalid choice.")
                continue

            print("Result:", result)
            history.append((choice, result))

        except ZeroDivisionError:
            print("Error: Division by zero.")
        except ValueError:
            print("Error: Invalid mathematical value.")
        except OverflowError:
            print("Error: Number is too large.")
        except NegativeSqrtError as e:
            print("Error:", e)
        else:
            print("Calculation successful.")
        finally:
            print("Audit Status: Calculation attempt completed.")

    except ValueError:
        print("Please enter a valid menu choice.")

print("\nValid Calculation History:")
for item in history:
    print(item)
