

# For PayRoll System:



from abc import ABC, abstractmethod


class TimeCard():
    
    def __init__(self):
        self.hours = 0 
        
    def log(self, hours):
        self.hours += hours
        
    def total_hours(self):
        return self.hours 
        
     
     
class Employee(ABC):
    
    def __init__(self, name):
        self.name = name 
    
    @abstractmethod
    def calculate_pay(self):
        pass 
    
    def payslip(self):
        return f"{self.name}: ${self.calculate_pay():.2f}"



class SalaryEmployee(Employee):
    
    def __init__(self, name, annual_salary):
        #* super method so name is saved from employee 
        super().__init__(name) # was self.name = name  
        
        #! this makes an attribute private ( encapsualtion )
        self.__annual_salary = annual_salary
        
    #* abstract method
    def calculate_pay(self):
        return self.__annual_salary / 12
        
    
    def give_raise(self, percent):
        
        if percent <= 0:
            raise ValueError

        self.__annual_salary += self.__annual_salary * percent / 100
        

    
#* creates its own TimeCard inside its constructor, passes log_hours(hours) 
#* on to that time card, and pays hourly_rate * total hours.
class HourlyEmployee(Employee):
    
    def __init__(self, name, hourly_rate):
        #* super method so name is saved from employee 
        super().__init__(name) # was self.name = name  
        self.hourly_rate = hourly_rate
        
        #* composition
        self.time_card = TimeCard()
        
    def calculate_pay(self):
        return self.hourly_rate * self.time_card.total_hours()
    

    def log_hours(self, hours):
        self.time_card.log(hours)
        
        
    
class Department:
    def __init__(self, name):
        self.name = name
        self.employees = [] #* list of objects 

    def add_employee(self, employee):
        self.employees.append(employee)

    def total_payroll(self):
        total = 0
        for person in self.employees:
            total += person.calculate_pay()
        return total
        
    
alice = SalaryEmployee("Alice", 60000)
bob = HourlyEmployee("Bob", 20)
bob.log_hours(8)
bob.log_hours(7)

eng = Department("Engineering")
eng.add_employee(alice)
eng.add_employee(bob)
print(alice.payslip())
print(bob.payslip())
print(eng.total_payroll())

alice.give_raise(10)
print(alice.payslip())

hr = Department("HR")
hr.add_employee(alice)
print(hr.total_payroll())

for action in [lambda: Employee("Eve"),
               lambda: alice.give_raise(-5),
               lambda: alice.__annual_salary]:
    try:
        action()
    except Exception as e:
        print(type(e).__name__)
        
    
# example output: 
# Alice: $5000.00
# Bob: $300.00
# 5300.0
# Alice: $5500.00
# 5500.0
# TypeError
# ValueError
# AttributeError