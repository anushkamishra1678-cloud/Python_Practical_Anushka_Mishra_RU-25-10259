
# Name: Anushka Mishra
# ERP ID: RU-25-10259
# Unit: 3
# Question Number: 3.2

class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        print("\nEmployee ID:", self.emp_id)
        print("Name:", self.name)
        print("Department:", self.department)
        print("Salary:", self.calculate_salary())


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra, da, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.hra = hra
        self.da = da
        self.bonus = bonus

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus

    def display_info(self):
        print("\n--- FULL TIME EMPLOYEE ---")
        super().display_info()
        print("HRA:", self.hra)
        print("DA:", self.da)
        print("Bonus:", self.bonus)


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate = hourly_rate
        self.hours = hours

    def calculate_salary(self):
        return self.hourly_rate * self.hours

    def display_info(self):
        print("\n--- PART TIME EMPLOYEE ---")
        super().display_info()
        print("Hourly Rate:", self.hourly_rate)
        print("Hours Worked:", self.hours)


class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance):
        super().__init__(emp_id, name, department, 0)
        self.stipend = stipend
        self.attendance = attendance

    def calculate_salary(self):
        return self.stipend * self.attendance / 100

    def display_info(self):
        print("\n--- INTERN ---")
        super().display_info()
        print("Fixed Stipend:", self.stipend)
        print("Attendance:", self.attendance, "%")


employees = []

while True:
    print("\n--- EMPLOYEE PAYROLL MENU ---")
    print("1. Add Full Time Employee")
    print("2. Add Part Time Employee")
    print("3. Add Intern")
    print("4. Display Payroll Report")
    print("5. Exit")

    try:
        choice = int(input("Enter choice: "))

        if choice == 5:
            break

        if choice in (1, 2, 3):
            emp_id = input("Enter Employee ID: ")
            if any(e.emp_id == emp_id for e in employees):
                print("Employee ID already exists.")
                continue

            name = input("Enter Name: ")
            department = input("Enter Department: ")

            if choice == 1:
                salary = float(input("Enter Base Salary: "))
                hra = float(input("Enter HRA: "))
                da = float(input("Enter DA: "))
                bonus = float(input("Enter Bonus: "))

                if min(salary, hra, da, bonus) < 0:
                    print("Values cannot be negative.")
                    continue

                emp = FullTimeEmployee(
                    emp_id, name, department, salary, hra, da, bonus
                )

            elif choice == 2:
                rate = float(input("Enter Hourly Rate: "))
                hours = float(input("Enter Hours Worked: "))

                if rate < 0 or hours < 0:
                    print("Values cannot be negative.")
                    continue

                emp = PartTimeEmployee(
                    emp_id, name, department, rate, hours
                )

            else:
                stipend = float(input("Enter Fixed Stipend: "))
                attendance = float(input("Enter Attendance Percentage: "))

                if stipend < 0 or not 0 <= attendance <= 100:
                    print("Invalid stipend or attendance.")
                    continue

                emp = Intern(
                    emp_id, name, department, stipend, attendance
                )

            employees.append(emp)
            print("Employee added successfully.")

        elif choice == 4:
            if not employees:
                print("No employee records found.")
                continue

            total = 0
            print("\n===== MONTHLY PAYROLL REPORT =====")

            for emp in employees:
                emp.display_info()
                salary = emp.calculate_salary()
                print("Monthly Salary:", salary)
                total += salary

            print("\nTotal Employees:", len(employees))
            print("Total Monthly Expenditure:", total)

        else:
            print("Invalid choice.")

    except ValueError:
        print("Please enter valid numeric input.")

print("Payroll System Closed.")
