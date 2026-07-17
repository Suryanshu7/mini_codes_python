salary = float(input("Enter a salary: "))
if salary < 0:
    raise ValueError("Salary can not be negative")
else:
    print(f"Your salary is {salary}")


age = int(input("Enter your age: "))
if age < 0:
    raise ValueError("Your age can not be negative")
else:
    if age >= 18 :
        print(f"you can vote")
    else:
          print(f"you are not able to vote")