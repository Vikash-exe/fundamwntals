# list1 = input("Enter the list to check: ")
# input_list1 = list1.split()
# list1_c = [str(x) for x in input_list1]
# print("The first list is: ",list1_c)

# list2 = input("Enter the second list to check: ")
# input_list2 = list2.split()
# list2_c = [str(x) for x in input_list2]
# print("The second list is: ",list2_c)


# list1_copy = list1_c.copy()
# list2_copy = list2_c.copy()

# list1_copy.reverse()
# list2_copy.reverse()
# print(list1_copy)
# print(list2_copy)

# if (list1_copy == list1_c):
#     print("pelindrome")
# else:(print("not pelindrome"))

# if (list2_copy == list2_c):
#     print("pelindrome")
# else:(print("not pelindrome"))

# list1 = ["a", "b", "c", "d","a", "a","b", "c","c"]
# list1.sort()
# list1.reverse()
# print("the provided and sorted list is: ", list1)
# print(list1.count("b"))
################################################################################
# dict = {
#     "din" : "chauhattar",
#     "saal" : "nhipta",
#     "log" : "bahute",
#     "umar" : {
#         "pehle":"kam tha",
#         "fir":"jyada hua",
#     },
# }
# print(dict)
# dict["saal"] = "terah" #updating the value of an existing key
# print(dict)
# dict["umar"]["baad me"] = "aur jyada hogya" #adding a new key-value pair in nested dictionary
# print(dict)
# print(dict["umar"]["baad me"])
################################################################################        
# dict = {
#     "din" : "chauhattar",
#     "saal" : "nhipta",
#     "log" : "bahute",
#     "umar" : {
#         "pehle":"kam tha",
#         "fir":"jyada hua",
#     },
# }

# print(dict.keys())
################################################################################

# dict = {
#     "table" : ["a list of furniture", "a list of facts and figures"],
#     "chair" : "a seat for one person",
# }
# print(dict)
# print(dict["table"][1])
################################################################################
# subject1 = set()
# subject1.add("maths") # Adding subjects to subject1 one by one
# subject1.add("science")
# subject1.add("english")
# print(subject1)
# subject2 = set()
# subject2.add("science")
# subject2.add("geography")
# subject2.add("maths")
# subject2.add("geography")
# print(subject2)
# print(len(subject1.union(subject2)))
# subject3 = {"java", "python", "c++"} # Adding subjects to subject3 in one go
# print(subject3.union(subject1 , subject2))
# print(len(subject3.union(subject1 , subject2)))
################################################################################

# dict = {}
# dict["subject1"] = input("Enter marks for subject1 (comma separated): ").split(",")
# dict["subject2"] = input("Enter marks for subject2 (comma separated): ").split(",")
# dict["subject3"] = input("Enter marks for subject3 (comma separated): ").split(",")
# print(dict)
# print("The highest marks for subject1 are: ", max(dict["subject1"])) #using max() function to get the highest marks since dict values are unordered

################################################################################


