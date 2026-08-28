employees = []

departments = [
    "Human Resources",
    "Information Technology",
    "Operations",
    "Marketing",
    "Finance",
    "Sales"
]

for i in range(1, 101):

    employee = {
        "S.No": i,
        "Employee ID": f"EMP{i:03d}",
        "Employee Name": f"Employee{i}",
        "Phone Number": f"98{i:08d}",
        "Department": departments[(i - 1) % 6],
        "Position": "Employee",
        "City": "Mumbai",
        "Salary": 25000 + ((i - 1) % 15) * 3000,
        "Experience": 1 + ((i - 1) % 12)
    }

    employees.append(employee)


# Display all employees
for employee in employees:
    print(employee)