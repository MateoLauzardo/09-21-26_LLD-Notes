




class BankAccount():
    def __init__(self, owner:str):
        self.owner = owner
        self.balance = 0 
        
    def deposit(self, amount):
        if amount <= 0: 
            return False 
        else:
            self.balance += amount 
            return True 

    
    def withdraw(self, amount):
        new_number = self.balance - amount 
        
        if new_number < 0: 
            return False 
        else:
            self.balance -= amount  
    
    def get_balance(self):
        return self.balance 
    
    
acct = BankAccount("Ana")
# print(acct.deposit(100))
# print(acct.withdraw(30))
# print(acct.withdraw(500))
# print(acct.get_balance())


from abc import ABC, abstractclassmethod
import math


class Shape(ABC):
    
    @abstractclassmethod
    def area(self):
        pass
    
    
class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height 

    def area(self):
        return self.width * self.height
        
    
    

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius 
        
    def area(self):
        return 3.14 * (math.pow(self.radius, 2)) 



def total_area(Shapes:list):
    
    total = 0 
    
    for shape in Shapes:
        total += shape.area()
        
    return total


shapes = [Rectangle(2, 3), Circle(1)]
print(total_area(shapes))