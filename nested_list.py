import re

from ragular_expression_intro import message

# sub()
s1 = "Sunday , monday , tuesday, monday,Sunday,Saturday"
pet = "S[a-z]+"
replacement = "friday"
result = re.sub(pet,replacement,s1)
print(result)


result = re.sub(pet,replacement,s1,count=3)
print(result)


messages = """Hello My Name Is Suryanshu Negi. From Uttarakhand. Or I Am Learning python 3.13.
Lession in Regex function of Sub(),We can replace the pattern with a given string as well."""

pet = r'Regex'
replacement = "regular expression"
result = re.sub(pet,replacement,messages)
print(result)

pet = r'Regex'
replacement = "regular expression"
result = re.sub(pet,replacement,messages, flags=re.IGNORECASE)
print(result)

phone_number = "+91 9528014240,+91 8077809115"
pattern = r"[+-]"
replacement = r"*"
print(re.sub(pattern,replacement,phone_number))