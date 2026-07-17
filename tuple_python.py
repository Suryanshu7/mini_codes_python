"""
Opening file in python
open("file_name.txt",mode_to_open)
mode = r,w,a,x,t,b => 'rt' is default mode

"""

file_handler = open("practice.txt","rt")
# read()
# content = file_handler.read()
# readline()
# line1 = file_handler.readline()
# line2 = file_handler.readline()
# line3 = file_handler.readline()
# line4 = file_handler.readline()# line4 is empty string

# print(f"line1: {line1}\nline2: {line2}\nline3: {line3}\nline4: {line4}")
# print(f"line2: {line2}")
# print(f"line3: {line3}")
lines = file_handler.readlines()
print(f"lines: {lines}")
print(type(lines))
for line in lines:
    print(line.rstrip('\n'))
    print(type(line))


# read operation
# closing a file => close()
file_handler.close()
