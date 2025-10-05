# def sumcal(a,b):
#     return a+b
# print(sumcal(5,6),sumcal(15,20 ),sep="$")
# print(sumcal(23,45),sumcal(100,200))
#################################################################
# list1=[1,2,3,4,5]
# def prntlen(a):
#     return len(a)

# print(prntlen(list1))
#################################################################
# list1 = ["rohit", "sachin", "dhoni", "virat"]
# def prntname(list):
#     for x in list:
#         print(x, end=" ")
# prntname(list1)
#################################################################
# n=int(input("enter the number: "))
# def fact(a):
#     facto=1
#     for i in range(1,n+1):
#         facto = facto*i
#     return facto    
# print(fact(n))
#################################################################
# i=50
# def recu(i):
#     if i==0:
#         return
#     print(i)
#     recu(i-2) #using tail recursion
# recu(i)
#################################################################
# n=5
# def sumnat(n):
#     if n==1:
#         return 1
#     sum = n+sumnat(n-1) #using recursion
#     return sum
# print(sumnat(n))
#################################################################
# list1 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# def showelem(list, indx):
#     if indx == len(list):
#         return
#     print(list[indx])
#     showelem(list, indx + 1)  # using recursion
# showelem(list1, 0)
   