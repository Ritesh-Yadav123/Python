1.

# class BankAccount:
#     def __init__(self,a,own,balance=0):
#         self.account_number=a
#         self.owner_name=own
#         self.balance=balance

#     def deposit(self,amount):
#         self.balance+=amount
#         return self.balance
    
    
#     def withdraw(self,amount):
#         if(self.balance>=amount):
#             self.balance-=amount
#             return self.balance
#         else:
#             return "GREATER THEN BALANCE"
        
    
#     def check_balance(self):
#         return self.balance


# a1=BankAccount(12345,"ritesh",123)
# print(a1.withdraw(1000))
# a1.deposit(1200)
# print(a1.withdraw(1000))
# print(a1.check_balance())

# 2.
# class Book:
#     def __init__(self,title,auther,review=[]):
#         self.auther=auther
#         self.review=review
#         self.title=title

#     def addReview(self,r):
#         return self.review.append(r)
    
#     def countReview(self):
#         return len(self.review)
    
#     def displayReview(self):
#         for x in self.review:
#             print(x)
    
# b1=Book("hcl","Ritesh")
# b1.addReview("vikas")
# b1.addReview("ritvik")
# b1.addReview("roshani")
# b1.addReview("laxmi")

# print(b1.countReview())

# b1.displayReview()


# 3.
# class Student:
#     def __init__(self,name=" ",roll=0,marks=0):
#         self._name=name
#         self._roll=roll
#         self._marks=marks
    
#     def setter(self,m=None,r=None):
#         if m is not None:
#             if m>=0:
#                 self._marks=m
#             else:
#                 print("must be greater than 0")
        
#         if r is not None: 
#             if r>0 and r<100:
#                 self._roll=r
#             else:
#                 return print("must be between 1 and 100")
        
    
#     def getter(self):
#         return f"{self._name} {self._marks} {self._roll}"
        
    
# s1=Student("Ritesh",56,23)
# s1.setter(-34,-43)
# print(s1.getter())


# 4.
# class Shape:
#     def area(self):
#         print("area is the total internal volume")
# class Circle(Shape):
#     def area(self):
#         print("area is 2 pi r")
# class Rectangle(Shape):
#     def area(self):
#         print("area is l x b")
# class Triangle(Shape):
#     def area(self):
#         print("area is 1/2 * l* b")

# t1=Triangle()
# t1.area()


# 5.
# class Vehicle:
#     def __init__(s,brand,model):
#         s.brand=brand
#         s.model=model

# class Bike(Vehicle):
#     def __init__(s,brand,model,engine):
#         super().__init__(brand,model)
#         s.engine_cc=engine
    
#     def details(self):
#         print(f"{self.brand} {self.model} {self.engine_cc}")
    
# class Car(Vehicle):
#     def __init__(s,brand,model,seat):
#         super().__init__(brand,model)
#         s.seat=seat
#     def details(self):
#         print(f"{self.brand} {self.model} {self.seat}")
    
# c1=Car("Maruti","2034",4)
# c1.details()

# 7.
# class Person:
#     def __init__(self,name,age=None,address=None):
#         self.name=name
#         self.age=age
#         self.address=address
    
#     def details(self):
#         print(f"{self.name}, {self.age}, {self.address}")

# p1=Person("Ritesh")
# p2=Person("Ritesh",34)
# p3=Person("Ritesh",56,"Lucknow")
# p1.details()
# p2.details()
# p3.details()       


# 8.
# class Player:
#     player_count=0
#     def __init__(self,name,level):
#         self.name=name
#         self.level=level
#         Player.player_count+=1

#     def counts(self):
#         print(Player.player_count)

# p1=Player("Ritesh",2)
# p2=Player("Sunil",3)
# p3=Player("Lalu",5)
# p4=Player("Raghu",75)

# p3.counts()

# 9.
class Harbivore:
    def __init__(self):
        self.work="EATS PLANTS"

class Carnivore:
    def __init__(self):
        self.work="EATS FLESH"

class Omnivore:
    def __init__(self):
        self.work="EATS PLANTS AND FLESH"

class Bear(Harbivore, Carnivore, Omnivore):
    def __init__(self):
        Omnivore.__init__(self)
    
    def detail(self):
        print(self.work)

b1=Bear()
b1.detail()




    
    








        