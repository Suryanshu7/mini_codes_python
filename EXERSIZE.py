from operator import mul


def add(a,b,c=10):
    return a+b+c

result = add(c=10,a=30,b=20)
print(result)
result_1 = result*add(10,20,30)
print(result_1)


def args(*numbers):
    return sum(numbers)

results = add(10,20,20)
print(results,type(results))
result_2 = results*10
print(result_2)


def student_details(id,name,*marks):
   if len(marks)== 0:
       print(f"{name} with id {id} was absent ")
   else:
    percentage = sum(marks)/len(marks)
    print(f"{name} with id {id} secured {percentage}%")

student_details("A","jon",86,57,46,95,86,97)
student_details("D","aman")
student_details("B","mohan",100,74,65,46,75,56)
student_details("C","rohan",46,76,46,97,97,36,)