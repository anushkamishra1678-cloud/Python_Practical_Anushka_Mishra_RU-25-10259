
# Name: Anushka Mishra
# ERP ID: RU-25-10259
# Unit: 1
# Question Number: 1.1

while True:
    print("\n--- NUMBER THEORY MENU ---")
    print("1. Prime Factors and Prime Check")
    print("2. Armstrong and Palindrome")
    print("3. GCD and LCM")
    print("4. Numeric Pyramid")
    print("5. Future Option")
    print("6. Exit")

    try:
        choice = int(input("Enter choice: "))
    except ValueError:
        print("Invalid input! Enter a number.")
        continue

    if choice == 1:
        try:
            n = int(input("Enter a positive number: "))
            if n <= 0:
                print("Enter a positive number.")
                continue
            num = n
            factors = []
            i = 2
            while i <= num:
                if num % i == 0:
                    factors.append(i)
                    num //= i
                else:
                    i += 1
            print("Prime Factors:", factors)
            if n > 1 and len(factors) == 1:
                print("Prime Number")
            else:
                print("Not a Prime Number")
        except ValueError:
            print("Invalid number!")

    elif choice == 2:
        try:
            n = int(input("Enter a number: "))
            if n < 0:
                print("Enter a non-negative number.")
                continue
            temp = n
            total = 0
            power = len(str(n))
            while temp > 0:
                digit = temp % 10
                total += digit ** power
                temp //= 10
            if total == n:
                print("Armstrong Number")
            else:
                print("Not an Armstrong Number")
            if str(n) == str(n)[::-1]:
                print("Palindrome Number")
            else:
                print("Not a Palindrome Number")
        except ValueError:
            print("Invalid number!")

    elif choice == 3:
        try:
            a = int(input("Enter first number: "))
            b = int(input("Enter second number: "))
            x, y = abs(a), abs(b)
            while y != 0:
                x, y = y, x % y
            gcd = x
            if a == 0 and b == 0:
                print("GCD and LCM are undefined.")
            else:
                lcm = abs(a * b) // gcd if gcd != 0 else 0
                print("GCD:", gcd)
                print("LCM:", lcm)
        except ValueError:
            print("Invalid number!")

    elif choice == 4:
        try:
            rows = int(input("Enter number of rows: "))
            if rows <= 0:
                print("Enter a positive number.")
                continue
            for i in range(1, rows + 1):
                for j in range(1, i + 1):
                    print(j, end=" ")
                print()
        except ValueError:
            print("Invalid number of rows!")

    elif choice == 5:
        pass

    elif choice == 6:
        print("Exiting program...")
        break

    else:
        print("Invalid choice!")
        continue
