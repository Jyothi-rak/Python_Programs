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



# text count

text = "python programming"

count = {}

for char in text:
    if char != " ":
        count[char] = count.get(char, 0) + 1

print(count)