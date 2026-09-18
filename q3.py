class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.__salary = salary

    def get_salary(self):
        return self.__salary

    def set_salary(self, salary):
        self.__salary = salary


employee = Employee("Rahul", 30000)

print("Employee Name:", employee.name)
print("Salary:", employee.get_salary())

employee.set_salary(35000)

print("Updated Salary:", employee.get_salary())