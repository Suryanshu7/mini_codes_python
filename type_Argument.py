"""
Using in try: or except:
"""

x = int(input("Enter a number: "))
y = int(input("Enter another number: "))


try:

    result = x / y
    print(result)
except ZeroDivisionError:
    print("NameError, The dominator cannot be 0!")
try:
    x = int(input("Enter a number: "))
    y = int(input("Enter another number: "))

    result = x / y
    print(result)
except ZeroDivisionError:
    print("NameError, The dominator cannot be 0!")
except ValueError:
    print("Input should be a digits")
