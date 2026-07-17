# set are non-sequential collection on items
# sets not allow duplication elements
set1 = {1,2,3,4,5,6,7,8,9,3}
print(set1)

# lenth
print(len(set1))


nums = {1,2,3,4,5,6,7,8,9,3}
num2 = {3 + 5 }
# concatenation
# print(nums + num2) # error

# repeating set
# print(nums * 10) # error

# tuple in set

z = (233,234,24,24,534)
z = set(z)
print(z,type(z))

# UNION

A = {1,2,3,4,5,6,7,8,9}
B = {1,10,6,14,134,65,5}
C =  A.union(B)#(A|B)
print(C,type(C))

# intersection

inn = (A&B)
print(inn,type(inn))

#DIFFRENCE

diff = A.difference(B) #A - B
print(diff,type(diff))

# frozenset

fs = ({23,23,43,24})
print(fs,type(fs))
