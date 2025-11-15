class Employee:
    def __init__(self, emp_id, name, department, salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.salary = salary

    def display_details(self):
        print(f"ID: {self.emp_id}")
        print(f"Name: {self.name}")
        print(f"Department: {self.department}")
        print(f"Salary: {self.salary}")
        print("-" * 30)

emp1 = Employee(101, "Alice", "HR", 50000)
emp2 = Employee(102, "Bob", "IT", 60000)
emp3 = Employee(103, "Charlie", "Finance", 55000)
employees = [emp1, emp2, emp3]

print("Employee Details:\n")
for emp in employees:
    emp.display_details()
