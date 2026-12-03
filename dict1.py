students={"name":"Prachi","age":20,"course":"Python"}
print(students)
print(students["name"])
print(students["age"])
print(students["course"])
print(students.get("name"))
print(students.get("age"))
print(students.get("course"))
for key in students:
    print(key, ":", students[key])
for value in students.values():
    print(value)
for key, value in students.items():
    print(key, ":------", value)
Teachers={"name":"Poonam","age":20,"course":"Adv Excel"}
print(Teachers)
print(Teachers["name"])
print(Teachers["age"])
print(Teachers["course"])
students.update(Teachers)
print(students)