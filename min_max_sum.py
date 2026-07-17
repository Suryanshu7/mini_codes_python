# # list in python - slicing
#
# l1 = [1, 2, 3, 4, 5, 6, 7]
# l2 = [8,9,10,11,12,13]
# print(l1[2:5:])
# # concatenation of list
# print(l1 + l2)
#
# # repeat in python
# print(l1 * 5)
#
# # append in python
#
# fruits = ["apple", "banana", "cherry"]
# fruits.append("orange")
# print(fruits)
#
# fruits.append(["mango","stroberry"])
# print(fruits)


'''

extend()
remove()
pop()
# '''
from PythonProject.f_string import language

# from PythonProject.list_python import days_of_week
#
# a = ["apple", "banana", "cherry"]
# b = [10,"grape",23.3]
# a.extend(b)
# print(a)
#
# #remove()
# a.remove("banana")
# print(a)
#
# #pop()
# a.pop(3)
# print(a)
# a.pop(-2)

'''
reverse() 
sort()
count()
membership()
# '''
# days_of_week = ["mon","tue","wed","thur","fri","sat","sun"]
# print(days_of_week)
# #reverse
# days_of_week.reverse()
# print(days_of_week)
# num = [1,3,32,34,35,2,4,2,3523,35,243,34,1,3,5,4,7,9,0]
# print(num)
# #sort()
# num.sort()
# print(" ascending sorted list :",num)
# num.sort(reverse=True)# reverse is a arguments
# print(" descending sorted list :",num)

# count method
'''
numbers = [1,34,2,3,4,3,2,4,2,32,2,2,1,3,3,5,8,0,6,3,5,56,67,8,]
item = (f"The list is {numbers}")
print(item)
counts = int(input("enter a number to count from this list:"))
c = numbers.count(counts)
print(f"occcurence of {counts} is {c}")
'''
#membership method = in , not in

language = ["python","java","c++","c#"]
print("javascript" in language) #true
print("c++" in language) #true
if "c+" in language: # false
    print("c++  is a programming language")

# not in
if "javascript" not in language: # True
    print("javascript  is a programming language")