
# Name: Anushka Mishra
# ERP ID: RU-25-10259
# Unit: 2
# Question Number: 2.2

operations = 0

def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n-1)

def list_sum(lst):
    if len(lst) == 0:
        return 0
    return lst[0] + list_sum(lst[1:])

def binary_search(lst, key, low, high):
    if low > high:
        return -1
    mid = (low + high) // 2
    if lst[mid] == key:
        return mid
    elif key < lst[mid]:
        return binary_search(lst, key, low, mid-1)
    else:
        return binary_search(lst, key, mid+1, high)

def add(a, b=10):
    global operations
    operations += 1
    local_result = a + b
    return local_result

def show_details(name, age):
    print("Name:", name)
    print("Age:", age)

while True:
    print("\n1. Fibonacci")
    print("2. Factorial")
    print("3. Recursive List Sum")
    print("4. Binary Search")
    print("5. Default and Keyword Arguments")
    print("6. Data Transformation Pipeline")
    print("7. Exit")

    try:
        choice = int(input("Enter choice: "))

        if choice == 1:
            n = int(input("Enter number of terms: "))
            if n < 0:
                print("Enter positive number.")
                continue
            for i in range(n):
                print(fibonacci(i), end=" ")
            print()

        elif choice == 2:
            n = int(input("Enter number: "))
            if n < 0:
                print("Negative number not allowed.")
                continue
            print("Factorial:", factorial(n))

        elif choice == 3:
            lst = list(map(int, input("Enter numbers: ").split()))
            print("List Sum:", list_sum(lst))

        elif choice == 4:
            lst = sorted(map(int, input("Enter numbers: ").split()))
            key = int(input("Enter search element: "))
            print("Sorted List:", lst)
            print("Position:", binary_search(lst, key, 0, len(lst)-1))

        elif choice == 5:
            n = int(input("Enter number: "))
            print("Default Argument:", add(n))
            print("Keyword Argument:", add(a=n, b=5))
            show_details(age=18, name="Student")
            print("Global Operations:", operations)

        elif choice == 6:
            lst = list(map(int, input("Enter numbers: ").split()))
            clean = list(filter(lambda x: x >= 0, lst))
            even = list(filter(lambda x: x % 2 == 0, clean))
            discounted = list(map(lambda x: x * 0.9, even))
            squared = list(map(lambda x: x ** 2, even))
            print("Cleaned List:", clean)
            print("Even Numbers:", even)
            print("Discounted Values:", discounted)
            print("Squared Values:", squared)

        elif choice == 7:
            break

        else:
            print("Invalid choice.")

    except ValueError:
        print("Please enter valid input.")
