import pickle

Students = {
    'Student1':{'Id':1,'name':'ram','percent':89,'Sports':False},
    'Student2':{'Id':2,'name':'Geeta','percent':98,'Sports':False},
    'Student3':{'Id':3,'name':'ramesh','percent':97.2,'Sports':True},#percent:9
}
print(Students)
print(type(Students))
# serialization
with open("Student.bin","wb") as ff:
    for student in Students:
        pickle.dump(Students[student], ff)

# deserialiation
with open("Student.bin","rb") as ff:
  while True:
      try:
          data = pickle.load(ff)
          print(data,type(data))
      except EOFError:
          print("Done")
          break
# prints of the names of the students who secured 90 or more marks and create a list.
Students_90_list = []
with open("Student.bin","rb") as ff:
  while True:
      try:
          data = pickle.load(ff)
          if data['percent']>90:
            Students_90_list.append(data['name'])
      except EOFError:
            print("Done")
            break

print(f"This is the topper in our School: {Students_90_list}")