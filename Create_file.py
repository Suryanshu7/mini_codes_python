"""
compound interest  Amount  = P * (1+R/100)**T
CI =  amount - principle
"""

principle = float(input("What is the principle:"))
Rate = float(input("What is the rate of interest:"))
Time = float(input("What is the time:"))
#Amount1 = principle * (1 + Rate/100) ** Time
Amount2 = principle * pow((1 + Rate/100) , Time)
ci = Amount2 - principle
print("Total compound interest = ",  Amount2 + principle)
print("compound interest = ",  ci)
