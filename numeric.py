import re

with open("student_details","rt") as fh:
    data = fh.read()
    print(data)

pattern = r"[a-zA-Z0-9_.-]+[@][a-z]+[.][a-z]+"
matches = re.finditer(pattern,data)
for match in matches:
        print(match)

pattern = r"[a-zA-Z0-9_.-]+[@][a-z]+[.][a-z]+"
matches = re.finditer(pattern,data)
for match in matches:
        print(match)




