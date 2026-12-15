student = {
    "name": "Rahul",
    "age": 25,
    "course": "Python"
}

print(student)
print(student["name"])
print(student["age"])



student["city"] = "Bangalore"

print(student)


student = {
    "name": "Rahul",
    "subjects": ["Python", "SQL", "Linux"],
    "marks": [85, 90, 88]
}

print(student["subjects"])
print(student["subjects"][0])
print(student["marks"][2])