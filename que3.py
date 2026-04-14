# with(open(r"C:\Users\raush\Desktop\practice.txt","r")) as f:
#     # f.write("Hi everyone,\n Welcome to the world of Python programming.\n Ok bye")
#     data = f.read()
#     new_data = data.replace("Python", "java")
#     print(new_data)

#     with(open(r"C:\Users\raush\Desktop\practice.txt","w")) as f:
#         f.write(new_data)




# Abstraction in Python
# class Student:
#     college_name = "Greater Noida Institute of Technology"

#     def __init__(self, name, marks):
#         self.name = name
#         self.marks = marks

#     def welcome(self):
#         print("welcome to the world of programming,", self.name)

#     def get_marks(self):
#         return self.marks

# s1 = Student("Raushan", 85)
# s1.welcome()
# print(s1.get_marks())

# class Account:
#     def __init__(self, balance, account_no):
#         self.balance = balance
#         self.account_no = account_no
# # debit method
#     def debit(self, amount):
#         self.balance -= amount
#         print("Rs.", amount, "withdrawn from account number", self.account_no)
#         print("Current balance:", self.balance)


# # credit method
#     def credit(self, amount):
#         self.balance += amount
#         print("Rs.", amount, "credited to account number", self.account_no)
#         print("Current balance:", self.balance)


# acc1 = Account(10000, "1234567890")
# acc1.debit(2000)
# acc1.credit(5000)

# print(acc1.balance)
# print(acc1.account_no)



#  del keyword

# class Student:
#     def __init__(self, name):
#         self.name = name

# s1 = Student("Raushan")
# print(s1.name)
# del s1.name
# print(s1.name)        


# Inheritance in Python
class Car:
    @staticmethod
    def start():
        print("car started")
    @staticmethod
    def stop():
        print("car stopped")

class Toyota(Car):
   def __init__(self, name):
       self.name = name

car1 = Toyota("Camry")
car2 = Toyota("Corolla")

print(car1.start())
print(car2.stop())