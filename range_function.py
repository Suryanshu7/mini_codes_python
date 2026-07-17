"""
"a" mode => Append mode

"""

fh = open("file.txt","at")

fh.write("\nThis is a Appending mode using 'a'.\n")
fh.write("'a' mode is used to add new content at the end of the file.\n")
fh.write("Good bye!\n")
fh.close()

