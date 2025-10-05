# class balak:
#     def __init__(self,name,age):
#         self.name = name
#         self.age = age
#     saukh = "khelna"

# B1 = balak("sachin",24)
# B2 = balak("dhoni",25)
# B1.saukh = "padhna"
# print(B1.name,B1.age,B1.saukh)
# print(B2.name, B2.age, B2.saukh)
# print(B1)
##############################################
# class marad:
#     def __init__(self,name,age):
#         self.name = name
#         # self.__age = age # private variable
#         self.age = age
#     @staticmethod  # static method - decorator
#     def akad():
#         print("hum to mard hai ji")
# print(marad.akad())
# m1 = marad("sachin",24)
# print(m1.age)
################################################
# class person:
#     def __init__(self,name,age):
#         self.__name = name
#         self.age = age
#     def nameshow(self):
#         return self.__name
# p1 = person("sachin",24)
# print(p1.nameshow())   
# print(p1.age)
# print(p1.__name)  # private variable cannot be accessed directly
################################################
# class A:
#     def show1(self):
#         print("in class A")
# class B:
#     def show2(self):
#         print("in class B")
# class C(A,B):  # multiple inheritance, and since A is written first, it is given priority
#     def show3(self):
#         print("in class C")
# p1 = C()
# p1.show1()
# p1.show2()
# p1.show3()
################################################
# class car:
#     def __init__(self,brand,model):
#         self.brand = brand
#         self.model = model
#     def condition(self,age):
#         self.age = age
#         if age < 5 and self.brand == "BMW":
#             print("car is new")
#         else:
#             print("car is old")
# c1 = car("BMW","X5")
# c1.condition(3)

# print(c1.brand,c1.model)
################################################
# class person:
#     name = "sachin"

#     @classmethod
#     def changename(cls,newname): # class method to change name of class variable
#         cls.name = newname
# p1 = person()
# p1.changename("Gholtu Kumar")
# print(p1.name)
# print(person.name)
################################################
# class student:
#     def __init__(self,phy, chem,maths):
#         self.phy = phy
#         self.chem = chem
#         self.maths = maths
#     @property                  # decorator to access method as attribute
#     def total(self):
#         return self.phy + self.chem + self.maths
    
# s1 = student(90,80,70)
# print(s1.total)
################################################
# class imgnum:
#     def __init__(self,real,img):
#         self.real = real
#         self.img = img
#     def __add__(self,other):   # operator overloading for + operator (called Dunder functions)
#         return imgnum(self.real + other.real, self.img + other.img)
#     def display(self):
#         print(f"{self.real} + {self.img}i")
# n1 = imgnum(2,3)
# n2 = imgnum(4,5)
# n3 = n1 + n2
# n3.display()
################################################
# class Employee:
#     def __init__(self, post, salary):
#         self.post = post
#         self.salary = salary
#     def showdetails(self):
#         print(f"Post: {self.post}\nSalary: {self.salary}")
# class Programmer(Employee):  # single inheritance
#     def __init__(self, post, salary, name, lang):
#         super().__init__(post, salary)  # to call parent class constructor
#         self.name = name
#         self.lang = lang
#     def showdetails(self):  # method overriding
#         super().showdetails()  # to call parent class method
#         print(f"Language: {self.lang}")
# p1 = Programmer("Developer", 50000, "sachin", "python")
# p1.showdetails()
################################################
# class order:
#     def __init__(self, item,price):
#         self.item = item
#         self.price = price
#     def __gt__(self, price2):  # operator overloading for > operator
#         return self.price > price2.price
# print("comparing two objects")
# o1 = order("laptop",50000)
# o2 = order("mobile",30000)
# print(o1 > o2)
################################################