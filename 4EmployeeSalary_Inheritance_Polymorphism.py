'''Employee Salary System — Inheritance and Polymorphism
Concept: Inheritance and Runtime Polymorphism
Create Employee with child classes Developer, Designer and Manager.
Every employee must have calculateSalary(), but the salary calculation must be different for each employee.
For example:
• Developer — basic salary + coding bonus
• Designer — basic salary + design bonus
• Manager — basic salary + management bonus
Store all employees in a common collection and calculate their salaries using the same method call.'''
class Employee:
    def __init__(self, name, basic_salary):
        self.name = name
        self.salary = basic_salary

    def calculateSalary(self):
        return self.salary
        
class Developer(Employee):
    def __init__(self, name, basic_salary,cbonus):
        super().__init__(name, basic_salary)
        self.bonus=cbonus

    def calculateSalary(self):
        return self.salary+ self.bonus
    
class Designer(Employee):
    def __init__(self, name, basic_salary,cbonus):
        super().__init__(name, basic_salary)
        self.bonus=cbonus
        
    def calculateSalary(self):
        return self.salary+ self.bonus

class Manager(Employee):
    def __init__(self, name, basic_salary,cbonus):
        super().__init__(name, basic_salary)
        self.bonus=cbonus

    def calculateSalary(self):
        return self.salary+ self.bonus
    
d=Developer("Dhanu",40000,3000)
de=Designer("Dhanya",30000,2000)
m=Manager("Daru",60000,5000)
print(d.calculateSalary())
print(de.calculateSalary())
print(m.calculateSalary())
    