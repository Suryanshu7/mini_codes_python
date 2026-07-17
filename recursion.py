"""
Simple Interest is : (P*R*T)/100
P = principal Amount
R = rate of interest
T = time of year

"""
principle = float(input("What is Your principal amount:"))
rate = float(input("What is Your rate of interest:"))
time = float(input("What is Your time of interest:"))
SI = (principle * rate * time)/100
print("Total Simple interest is:" , principle + SI)