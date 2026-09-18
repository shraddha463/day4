class Employee:
    def calculate_salary(self):
        print("Employee salary")


class FullTimeEmployee(Employee):
    def calculate_salary(self):
        print("Full-time employee salary: ₹40,000")


class PartTimeEmployee(Employee):
    def calculate_salary(self):
        print("Part-time employee salary: ₹20,000")


class Intern(Employee):
    def calculate_salary(self):
        print("Intern salary: ₹10,000")


employee1 = FullTimeEmployee()
employee2 = PartTimeEmployee()
employee3 = Intern()

employee1.calculate_salary()
employee2.calculate_salary()
employee3.calculate_salary()