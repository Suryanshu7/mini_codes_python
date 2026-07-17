# key:value pair on dictionary
# {key:value}

d = {
    "name": "surya",
    "age": 30,
    "profation":"Software Engineer"
}
print(d,type(d))
print(d["name"])


# update method

marks = {"maths":33,"english":34,"hindi":35,"science":40,"social science":38}
print(marks,type(marks))
print(id(marks))
marks["maths"] = 30
print(marks,type(marks))
print(id(marks))

d1 = {
    "x":10,
    "y":20,
}
print(d1,type(d1))
d1["z"] = 100
d1["y"] = 50
del d1["x"]
d2 = d1.pop("y")
print(d2,type(d2))
#  dict checks only value in membership operator => in



sem1 = {
    "hindi":33,
    "english":34,
    "maths":34,
    "science":39,
}
sem2 = {
    "hindi":33,
    "english":53,
    "chemestry":35,
    "bio":34,
}
sem1.update(sem2)
print(sem1,type(sem1))

# keys can not duplicated in a dict