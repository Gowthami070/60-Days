##                          OPP'S



'''
1. Create a Student class with name, age and marks. Display the details.
2. Create an Employee class with a constructor and calculate annual salary.
3. Create a Car class with start() and stop() methods.
4. Create a BankAccount class with deposit and withdraw methods.
5. Create a class variable college_name and an instance variable student_name.
Medium
6. Demonstrate single inheritance using Person and Employee.
7. Demonstrate multilevel inheritance using Animal, Dog and Puppy.
8. Demonstrate method overriding using Vehicle and Car.
9. Demonstrate encapsulation using a private bank balance.
10. Create a class with instance, class and static methods.
Advanced
11. Create an abstract class Shape with an abstract method area(). Implement it for Circle and Rectangle.
12. Demonstrate multiple inheritance using two parent classes.
13. Create a Library class that manages books using methods to add, remove and display books.
14. Create an employee management system using classes and objects.
15. Demonstrate polymorphism using different payment classes such as UPI, Card and Cash.
'''
#1.
'''
class Student:
    def __init__(self,name,age,marks):
        self.name=name
        self.age=age
        self.marks=marks
    def employee(self):
        print("Name :",self.name)
        print("Age :",self.age)
        print("Marks :",self.marks)
res=Student("Gowthami",21,78)
res.employee()
'''
#2.
'''
class Employee:
    def __init__(self,annual_salary):
        self.annual_salary=annual_salary
    def cal_sal(self):
        print("Annual salary :",self.annual_salary*12)
res=Employee(25000)
res.cal_sal()
'''
#3.
'''
class Car:
    def __init__(self,model):
        self.model=model
    def start(self):
        print(self.model,"Car is started")
    def stop(self):
        print(self.model,"car is stopped")
car1=Car("BMW")
car1.start()
car1.stop()
'''
#4.
'''
class BankAccount:
    def __init__(self,balance):
        self.balance = balance
    
    def deposit(self,amount):
        if amount > 0:
            self.balance = amount + self.balance
            print("Total balance :", self.balance)
        else:
            print("OOPSSs!,Amount must be positive")
            
    def withdraw(self, amount):
        if amount < self.balance:
            self.balance=self.balance-amount
            print("Total balance :",self.balance)
        else:
            print("oopss!!!, Withdraw is not possible")
            
res=BankAccount(5000)
res.deposit(2000)
res.withdraw(1000)
'''
#5.
'''
class College:
    #class variable
    college="NRIIT"
    
    def __init__(self,student_name):
        #instance variable
        self.student_name=student_name
        
    def details(self):
        print("College :",College.college)
        print("Student name :",self.student_name)
        
c1=College("Gowthami")
c1.details()
'''
#6.
#parent class
'''
class Person:
    def __init__(self,name,age):
        self.name=name
        self.age=age
        
    def display_person(self):
        print("Name :",self.name)
        print("Age :",self.age)

#child class
class Employee(Person):
    def __init__(self,name,age,salary):
        super().__init__(name,age)
        self.salary=salary
        
    def display_employee(self):
        self.display_person()
        print("Salary :",self.salary)
      
res=Employee("Kiran",23,30000)
res.display_employee()
'''
  #6.1
'''
class Vehicle:
    def __init__(self,brand,speed):
        self.brand=brand
        self.speed=speed
        
    def show_info(self):
        print("Vehical brand is :",self.brand)
        print("Vehicle speed is :",self.speed)
        
class Car(Vehicle):
    def __init__(self,brand,speed,fuel_type):
        super().__init__(brand,speed)
        self.fuel_type=fuel_type
        
    def display_info(self):
        self.show_info()
        print("Car fuel type is :",self.fuel_type)
        
car=Car("BMW",'240km/h','Disel')
car.display_info()
'''
#6.2
'''
class Animal:
    def __init__(self,name):
        self.name=name
    def eat(self):
        print(self.name,"is eating")

class Dog(Animal):
    def __init__(self,name):
        super().__init__(name)
    def bark(self):
        self.eat()
        print(self.name," is barking")
dog=Dog("Spitz")
dog.bark()
'''
#6.3
'''
class Shape:
    def __init__(self,color):
        self.color=color
        
    def display_color(self):
        print("color is :",self.color)

class Rectangle(Shape):
    def __init__(self,color,length,width):
        super().__init__(color)
        self.length=length
        self.width=width
        
    def cal_area(self):
        self.display_color()
        area = self.length * self.width
        print("Area =",area)

rec=Rectangle("Red",2,3)
rec.cal_area()
'''
#7.
'''
class Animal:
    def display(self):
        print("It is animal")
class Dog(Animal):
    def d_display(self):
        self.display()
        print("It is Dog")
class Puppy(Dog):
    def dd_display(self):
        self.d_display()
        print("It is puppy")
res=Puppy()
res.dd_display()
        '''
#7.1
'''
class Grandparent:
    def display(self):
        print("Gradeparent gave the land")

class Parent(Grandparent):
    def d_display(self):
        self.display()
        print("Parent gave the vehicle")

class Child(Parent):
    def dd_display(self):
        self.d_display()
        print("He wons the properties")

child=Child()
child.dd_display()
'''
#8.
'''
class Vehicle:
    def display(self):
        print("it is vehicle")

class Car:
    def display(self):
        print("It is a car")

car=Car()
car.display()
'''
#9.
'''
class Bank:
    def __init__(self,__balance):
        self.__balance=__balance
    def bank_details(self):
        print("Total balance =",self.__balance)
res=Bank(4000)
res.bank_details()
'''
#10.
'''
class Student:
    sch_name="Aaradhya"

    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
    def display_info(self):
        print("Student : ",self.name)
        print("Marks :",self.marks)
        print("School :",Student.sch_name)
    @classmethod
    def change_sch(cls,new_sch):
        cls.sch_name=new_sch
    @staticmethod
    def is_passing(marks):
        return marks>=40
s1=Student("Mahi",67)
s1.display_info()
Student.change_sch("Kushi")
s1.display_info()
print("Passed:",Student.is_passing(s1.marks))
'''
#11
'''
from abc import ABC, abstractmethod
import math

# Abstract Base Class
class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

# Subclass 1: Circle
class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return round(math.pi * (self.radius ** 2), 2)

# Subclass 2: Rectangle
class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width

# Example usage
circle = Circle(5)
rectangle = Rectangle(4, 6)

print(f"Circle Area: {circle.area()}")
print(f"Rectangle Area: {rectangle.area()}")
'''
#12
'''
class Father:
    def f1(self):
        print("Father")
class Mother:
    def m1(self):
        print("Mother")
class Me(Father,Mother):
    def m2(self):
        self.f1()
        self.m1()
        print("My self")
mm=Me()
mm.m2()
'''
#13.
'''
class Library:
    def __init__(self, library_name):
        self.library_name = library_name
        self.books = []

    def add_book(self, book_name):
        self.books.append(book_name)
        print(f"Added '{book_name}' to {self.library_name}.")

    def remove_book(self, book_name):
        if book_name in self.books:
            self.books.remove(book_name)
            print(f"Removed '{book_name}' from {self.library_name}.")
        else:
            print(f"'{book_name}' was not found in {self.library_name}.")

    def display_books(self):
        if not self.books:
            print(f"{self.library_name} currently has no books.")
        else:
            print(f"\nBooks available in {self.library_name}:")
            for idx, book in enumerate(self.books, start=1):
                print(f"{idx}. {book}")

# Example usage
lib = Library("City Central Library")
lib.add_book("Python Crash Course")
lib.add_book("Clean Code")
lib.add_book("Atomic Habits")

lib.display_books()

lib.remove_book("Clean Code")
lib.remove_book("Unknown Book")  # Tests handling a missing book
lib.display_books()
'''
#14.
'''
class Employee:
    def __init__(self, emp_id, name, department, salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.salary = salary

    def display(self):
        print(f"ID: {self.emp_id} | Name: {self.name} | Dept: {self.department} | Salary: ₹{self.salary}")


class EmployeeManagementSystem:
    def __init__(self):
        self.employees = []

    def add_employee(self, emp):
        # Prevent duplicate employee IDs
        for existing in self.employees:
            if existing.emp_id == emp.emp_id:
                print(f"Employee with ID {emp.emp_id} already exists.")
                return
        self.employees.append(emp)
        print(f"Added employee: {emp.name}")

    def display_all(self):
        if not self.employees:
            print("No employees found.")
            return
        print("\n--- Employee List ---")
        for emp in self.employees:
            emp.display()

    def search_employee(self, emp_id):
        for emp in self.employees:
            if emp.emp_id == emp_id:
                print("\nEmployee Found:")
                emp.display()
                return
        print(f"No employee found with ID {emp_id}.")

    def update_salary(self, emp_id, new_salary):
        for emp in self.employees:
            if emp.emp_id == emp_id:
                emp.salary = new_salary
                print(f"Updated salary for {emp.name} to ₹{new_salary}.")
                return
        print(f"No employee found with ID {emp_id}.")

    def remove_employee(self, emp_id):
        for emp in self.employees:
            if emp.emp_id == emp_id:
                self.employees.remove(emp)
                print(f"Removed employee: {emp.name}")
                return
        print(f"No employee found with ID {emp_id}.")


# --- Example Usage ---
ems = EmployeeManagementSystem()

# Creating Employee objects
e1 = Employee(101, "Karthik", "IT", 60000)
e2 = Employee(102, "Divya", "HR", 48000)
e3 = Employee(103, "Vikram", "Finance", 55000)

# Adding employees to the system
ems.add_employee(e1)
ems.add_employee(e2)
ems.add_employee(e3)

# Viewing, searching, updating, and deleting
ems.display_all()
ems.search_employee(102)
ems.update_salary(101, 65000)
ems.remove_employee(103)
ems.display_all()
'''
#15.
'''
# Base Class
class Payment:
    def pay(self, amount):
        raise NotImplementedError("Subclasses must implement the pay() method.")

# Child Class 1: UPI
class UPI(Payment):
    def __init__(self, upi_id):
        self.upi_id = upi_id

    def pay(self, amount):
        print(f"Paid ₹{amount} via UPI ({self.upi_id}). Instant transfer complete!")

# Child Class 2: Card
class Card(Payment):
    def __init__(self, card_number):
        self.card_number = card_number

    def pay(self, amount):
        masked = self.card_number[-4:]
        print(f"Paid ₹{amount} using Card ending in ****{masked}. OTP verified!")

# Child Class 3: Cash
class Cash(Payment):
    def pay(self, amount):
        print(f"Paid ₹{amount} in Cash. Receipt generated!")

# Polymorphic function: treats all payment objects the same way
def process_payment(payment_method, amount):
    payment_method.pay(amount)

# --- Example Usage ---
upi_pay = UPI("kiran@okicici")
card_pay = Card("4532015112838842")
cash_pay = Cash()

# Calling the same interface on different objects
for method in [upi_pay, card_pay, cash_pay]:
    process_payment(method, 1500)
'''






















