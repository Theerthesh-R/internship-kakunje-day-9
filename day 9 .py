# # # class company :
# # #     company_name='kakunje software'
# # #     location='mangalore'
# # #     def __init__(self,name,age):
# # #         self.name=name
# # #         self.age=age

        

# # #     def info(self):
# # #         print(f'company name {company.company_name}\n company location: {company.location} \n name: {self.name}\n age:{self.age}')

    
# # # s=company('theerthesh',21)
# # # s2=company('nithin',22)

# # # s.info()
# # # s2.info()



# # # Task 1: Student Class
# # # class Student:
# # #     def __init__(self, name, roll_no):
# # #         self.name = name
# # #         self.roll_no = roll_no

# # #     def display(self):
# # #         print("Name:", self.name, "Roll No:", self.roll_no)

# # # s1 = Student("theerthesh", 101)
# # # s2 = Student("nithin", 102)
# # # s1.display()
# # # s2.display()



# # # Task 2: Employee Constructor
# # # class Employee:
# # #     def __init__(self, emp_id, name, salary):
# # #         self.emp_id = emp_id
# # #         self.name = name
# # #         self.salary = salary

# # #     def show(self):
# # #         print(self.emp_id, self.name, self.salary)

# # # e1 = Employee(1, "theerthesh R", 30000)
# # # e1.show()

# # # Task 3: Class vs Instance Variable
# # # class College:
# # #     college_name = "ABC College"

# # #     def __init__(self, student_name, branch):
# # #         self.student_name = student_name
# # #         self.branch = branch

# # #     def display(self):
# # #         print(self.student_name, self.branch, College.college_name)

# # # c1 = College("theerthewh", "CSE")
# # # c2 = College("RITHESH", "AIML")
# # # c1.display()
# # # c2.display()




# # # class BankAccount:
# # #     def __init__(self, balance):
# # #         self.__balance = balance

# # #     def deposit(self, amount):
# # #         self.__balance += amount

# # #     def withdraw(self, amount):
# # #         if amount <= self.__balance:
# # #             self.__balance -= amount
# # #         else:
# # #             print("Insufficient balance")

# # #     def show_balance(self):
# # #         print("Balance:", self.__balance)

# # # b = BankAccount(1000)
# # # b.deposit(500)
# # # b.withdraw(300)
# # # b.show_balance()
# # # Task 5: Single Inheritance
# # # class Person:
# # #     def __init__(self, name, age):
# # #         self.name = name
# # #         self.age = age

# # # class Student(Person):
# # #     def __init__(self, name, age, marks):
# # #         super().__init__(name, age)
# # #         self.marks = marks

# # #     def display(self):
# # #         print(self.name, self.age, self.marks)

# # # st = Student("THEERTHU", 20, 85)
# # # st.display()

# # class Vehicle:
# #     def start(self):
# #         print("Vehicle started")

# # class Car(Vehicle):
# #     def drive(self):
# #         print("Car driving")

# # class ElectricCar(Car):
# #     def charge(self):
# #         print("Charging battery")

# # ec = ElectricCar()
# # ec.start()
# # ec.drive()
# # ec.charge()

# class Mobile:
#     def __init__(self, brand, price):
#         self.brand = brand
#         self.price = price

#     def show_details(self):
#         print(self.brand, self.price)

# m1 = Mobile("Samsung", 20000)
# m2 = Mobile("Apple", 80000)
# m3 = Mobile("Realme", 15000)

# m1.show_details()
# m2.show_details()
# m3.show_details()

class Laptop:
    def __init__(self, ram, processor, storage):
        self.ram = ram
        self.processor = processor
        self.storage = storage

    def display(self):
        print(self.ram, self.processor, self.storage)

l1 = Laptop("16GB", "i7", "512GB SSD")
l1.display()
