# Your code here
class Employee:
    def __init__(self,name, emp_id, salary, dept):
        self.name = name
        self.emp_id = emp_id
        self.salary = salary
        self.dept = dept
    def get_details(self):
        return f"[{self.emp_id}] {self.name} | {self.dept} | ₹{self.salary}"
    def give_raise(self,amount):
        if amount > 0:
            self.salary += amount
    def calculate_bonus(self):
        return 0.1 * self.salary
class Manager(Employee):
    def __init__(self,name,emp_id,salary,dept,team_size):
        super().__init__(name,emp_id,salary,dept)
        self.team_size = team_size
    def  calculate_bonus(self):
        return 0.2 * self.salary
    def approve_leave(self,emp_name):
        return f'{self.name} approved leave for {emp_name}'
class Intern(Employee):
    def __init__(self,name,emp_id,salary,dept,mentor):
        super().__init__(name,emp_id,salary,dept)
        self.mentor = mentor
    def  calculate_bonus(self):
        return 0.05 * self.salary
    def get_mentor(self):
        return f"{self.name}\'s mentor is {self.mentor}"
        
employees = [
    Employee("Rahul", "E001", 50000, "Engineering"),
    Manager("Priya", "M001", 90000, "Engineering", 8),
    Intern("Amit", "I001", 20000, "Engineering", "Priya"),
    Employee("Neha", "E002", 45000, "Marketing"),
    Intern("Rohan", "I002", 18000, "Marketing", "Neha")
]

for emp in employees:
    print(f"{emp.get_details()} | Bonus: ₹{emp.calculate_bonus()}")  