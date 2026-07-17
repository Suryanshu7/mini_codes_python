with open("file.txt","rt") as f:
    contents = f.read()

print(contents)

with open('file_11.txt', "xt") as t:
    t.write("this is a new txt file for 'with' function.\n Good bye")
    t.write("thats\' a abslutly a good cinema")

