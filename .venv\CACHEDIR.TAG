import json
Student = {
    'Student1':{'Id':1,'name':'ram','percent':89,'Sports':False},
    'Student2':{'Id':2,'name':'james','percent':98,'Sports':False},
    'Student3':{'Id':3,'name':'ramesh','percent':97.2,'Sports':True},#percent:9
}
print(Student)
print(type(Student))


# dump1 function
#
# with open("Student.json",'w') as fh:
#     json.dump(Student,fh,indent=4)
#
#
# # load function
# with open("Student.json","r") as fhh:
#    data =  json.load(fhh)
#
#    print(data)
#    print(type(data))
#update() function

 # read the old data from JSON file


with open("Student.json",'r') as f:
    data = json.load(f)
# update operation
data.update(Student)

# dump - write the updated data  in the json file
with open("Student.json",'w') as f:
    json.dump(data,f ,indent=4)
