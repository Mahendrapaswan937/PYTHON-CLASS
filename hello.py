# class car:
#     color = "blue"
#     brand = "mercedes"
# car1 = car()
# print(car1.color)
# print(car1.brand)


# class student:
#     def __init__(self, name, marks):
#         self.name = name
#         self.marks = marks
#         print("adding new student in Database..")
    

# s1 = student("karan" , 97)
# print(s1.name, s1.marks)
# s2 = student("chandan", 88)
# print(s2.name, s2.marks)



# class student:
#     def __init__(self, name ,marks):
#         self.name = name
#         self.marks = marks 
#     def get_avg(self):
#         sum = 0
#         for val in self.marks:
#             sum += val
#         print("hi" , self.name, "your avg score is:", sum/3)


# s1 = student("chandu bihari", [99,98,97])
# s1.get_avg()

# s1.name = "chandan"
# s1.get_avg()


# class Account:
#     def __init__(self, bal,acc):
#         self.bal = bal
#         self.account_no = acc

#     def debit(self,amount):
#         self.balance -= amount
#         print("Rs.", amount, "was debited")
#         print("total balance =", self.get_balance())

#     def credit(self,amount):
#         self.balance += amount
#         print("Rs.", amount, "was creadit")
#         print("total balance =", self.get_balance())

#     def get_balance(self):
#         return self.balance


# acc1 = Account(10000, 12345)
# acc1.debit(1000)
# acc1.credit(500)
# acc1.credit(4000)



# class student:
#     def __init__(self, name):
#         self.name = name

# id1 = student("chandan kumar")
# print(id1.name)
# del id1.name
  
 
# class Car:
#     color = "black"
#     @staticmethod
#     def start():
#         print("car started...")

#         @staticmethod
#         def stop():
#             print("car stopped.")

# class ToytotaCar(Car):
#     def __init__(self,name):
#         self.name = name

# Car1 = ToytotaCar("fortuner")
# Car2 = ToytotaCar("prius")

# print(Car1.color)
         

# class A:
#     varA = "welcome to class A"
# class B:
#     varB = "welcome to class B"
# class C:
#     varC = "welcome to class C"

# c1 = C()

# print(c1.varC)
# print(c1.varB)
# print(c1.varA)


# x = 12 
# y = 13

# temp = x
# x= y

# y = temp

# print(x)
# print(y)

# a = 50
# b = 60

# a,b = b,a

# print (a)
# print(b)

