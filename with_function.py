import re
message = "The current Python version is 3.13"
match_obj = re.search("The", message)
# print(match_obj)
if match_obj:
    print("Mujhe mill gya yehhhh",match_obj)
else:
    print("Abe yaar kha hai be ")

# the dot metacharacter and character class.
matchh_obj = re.search("[0-9][0-9]", message)
print(matchh_obj)

# . metacharacter
message_1 = "This year is 2026"
match_obj = re.search("[0-9].[0-9][0-9]", message_1)
print(match_obj)
