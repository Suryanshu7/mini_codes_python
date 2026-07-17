# mutability & immutability
# list are mutable
# tuple and string are immutable


s1 = "Python is crazy"
s2 = s1.replace("Python","java")
print(s2)

t1 = ["python","java","c++"]
print(id(t1))
t1.append("java")
print(id(t1))


l1 = ["ewrt","suryanshu","mohit"]
print(id(l1))
l1[0] = "surya"
print((l1))
print(id(l1))
