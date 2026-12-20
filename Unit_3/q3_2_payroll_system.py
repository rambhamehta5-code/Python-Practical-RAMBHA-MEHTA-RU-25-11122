# Name: Rambha Mehta
# Roll Number: RU-25-11122
# Unit: Unit 3
# Question Number: Q3.2 - University Employee & Payroll System

class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = float(base_salary)

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        return f"[{self.emp_id}] {self.name} ({self.department}) | Net Salary: Rs.{self.calculate_salary():.2f}"

class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra, da, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.hra = float(hra)
        self.da = float(da)
        self.bonus = float(bonus)

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus

    def display_info(self):
        return f"Full-Time | {super().display_info()}"

class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate = float(hourly_rate)
        self.hours_worked = float(hours_worked)

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked

    def display_info(self):
        return f"Part-Time | {super().display_info()}"

class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_factor):
        super().__init__(emp_id, name, department, stipend)
        self.attendance_factor = float(attendance_factor)

    def calculate_salary(self):
        return self.base_salary * self.attendance_factor

    def display_info(self):
        return f"Intern    | {super().display_info()}"

def main():
    employees = [
        FullTimeEmployee("E101", "Rambha Mehta", "CSE", 50000, 10000, 5000, 3000),
        PartTimeEmployee("E102", "Riya Sharma", "Data Science", 500, 40),
        Intern("E103", "Aman Verma", "Cyber Security", 15000, 0.9),
        FullTimeEmployee("E104", "Priya Patel", "AI/ML", 55000, 11000, 5500, 4000),
    ]

    print("--- Monthly University Payroll Report ---")
    total_expenditure = 0.0
    for emp in employees:
        print(emp.display_info())
        total_expenditure += emp.calculate_salary()

    print("-" * 55)
    print(f"Total Monthly Payroll Expenditure: Rs.{total_expenditure:.2f}")

if __name__ == "__main__":
    main()
