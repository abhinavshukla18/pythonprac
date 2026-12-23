class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
    def show(self):
        print(f"{self.name} earns ₹{self.salary}")

class Manager(Employee):
    def __init__(self, name, salary, team):
        super().__init__(name, salary) 
        self.team = team 
    
    def show(self): 
        super().show() 
        print(f"Manages a team of {self.team}")

e = Employee("Amit", 50000)
m = Manager("Rajeev", 90000, 5)
e.show() 
m.show() 