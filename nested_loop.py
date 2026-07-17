import re

s1 = "Python Is a Programming language....! python3.13 is currently installed"
print(s1)

# [A-Z][a-z][a-z]
pat = r"[a-z][a-z][a-z]"
match_obj = re.search(pat, s1)
# print(match_obj)
print(match_obj)
# \d and \D
# \d matches 1 digit character. Its is similar to [0-9]
pat = r"[a-z][a-z][a-z][a-z]\d"
match_obj = re.search(pat, s1)
print(match_obj)
# \D match  1 non-digit character. It is similar to [0-9]
pat = r"[0-9][.][0-9][0-9]\D"
match_obj = re.search(pat, s1)
print(match_obj)

# \s \S
# \s matches a by whitespace character. tab and  new line as well.
pat = r"[a-z][a-z][a-z]\s"
match_obj = re.search(pat, s1)
print(match_obj)
s2 = """hi there_
We are learning Python
"""
print(s2)
pat = r"[a-z][a-z][a-z]\s"
match_obj = re.search(pat, s2)
print(match_obj)

# S => opposite of \s. It except,Space, \n,\t
pat = r"[a-z][a-z][a-z]\S"
match_obj = re.search(pat, s2)
print(match_obj)

# \w - matches [a-z],[A-Z],[0-9], _
pat = r"[A-Z][a-z][a-z]\w"
match_obj = re.search(pat, s2)
print(match_obj)
# \W is opposite of \w  - matches a character of these [a-z],[A-Z],[0-9], _
pat = r"[a-z][a-z][a-z]\W"
match_obj = re.search(pat, s2)
print(match_obj)