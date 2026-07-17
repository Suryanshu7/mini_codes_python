#There are three types of operations on string - Membership,strip,replace
from itertools import count

s = "   ***Python Programming***   "
new = s.replace("*","")
result = s.strip().strip("*").replace("Programming","world")
print(result,len(result))
print("World"  in  result)

a = "me"
print(a * 3)
