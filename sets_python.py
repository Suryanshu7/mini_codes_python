# os.path.exists()
# import os

import  os
from pathlib import Path

from importlib.resources import path

file_name = "/home/suryanshu/PycharmProjects/PythonProject/file_11.txt"#"file_11.txt"

if os.path.exists(file_name):
    print("file exists")
else:
    print("file does not exist")

# pathlib.path.exists()
# from pathlib import Path
file_name1 = Path(str(input("Enter file name: ")))#.resolve()
if file_name1.exists():
    print("file exists.Cannot create file")
else:
    print("file does not exist,creating it")
    h = open(file_name1, "xt")
    h.write("Some Content is a good for file")
    h.close()