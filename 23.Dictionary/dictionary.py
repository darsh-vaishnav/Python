# #1.
# student={ "name": "Asha" ,"age": 19 }
# print(student)

# #2.
# id = {'name': 'Ravi', 'city': 'Pune'}
# print(id['city'])

# #3.
# product = {'item': 'pen', 'price': 10}
# product['price'] = 15
# print(product)

# # 4.
# person = {'name': 'Mina'}
# person.update({"course": "Python"})
# print(person)

# #5.
# color = {'red': '#f00', 'green': '#0f0', 'blue': '#00f'}
# color.pop('green')
# print(color)

#6.
result = {'Math': 90, 'Science': 85, 'English': 88}
for key,value in result.items():
    print(key,value)


# Problem 7 

data = {'name': 'Arun', 'age': 20}
key = "city"

if key in data:
    print(data[key])
else:
    print("Unknown")

# Problem 8 

data = {'book': 120, 'pen': 15, 'bag': 500}

total = 0

for price in data.values():
    total += price

print(total)

# Problem 9 

dict1 = {'a': 1, 'b': 2}
dict2 = {'b': 5, 'c': 3}

result = {}

for key, value in dict1.items():
    result[key] = value

for key, value in dict2.items():
    result[key] = value

print(result)

# Problem 10 

words = "apple pear apple mango pear apple".split()

result = {}

for word in words:
    if word in result:
        result[word] += 1
    else:
        result[word] = 1

print(result)

# Problem 11 

students = {'Asha': 82, 'Ravi': 95, 'Mina': 88}

highest = 0
name = ""

for student, marks in students.items():
    if marks > highest:
        highest = marks
        name = student

print(name, highest)

# Problem 12 

students = {
    'Asha': {'Math': 90, 'Science': 85},
    'Ravi': {'Math': 78, 'Science': 92}
}

name = "Ravi"
subject = "Science"

print(students[name][subject])

# Problem 13 

data = {'Asha': 101, 'Ravi': 102, 'Mina': 103}

result = {}

for name, id in data.items():
    result[id] = name

print(result)

# Problem 14

products = {'tea': 40, 'coffee': 80, 'juice': 60, 'water': 20}

minimum = 60

result = []

for product, price in products.items():
    if price >= minimum:
        result.append(product)

result.sort()

for product in result:
    print(product)

# Problem 15

departments = {
    'Sales': ['Asha', 'Ravi'],
    'Tech': ['Mina', 'Ravi']
}

result = {}

for department, employees in departments.items():
    for employee in employees:
        if employee in result:
            result[employee] += ", " + department
        else:
            result[employee] = department

for employee in sorted(result):
    print(employee + ": " + result[employee])



student = {
    "Name": "Darsh Vaishnav",
    "Age":18,
    "Course":"CSE-AI",
    "isStudent":True
}
print(student)
student["Age"]=19
print(student)
student.update({"Age":20,"University":"CG X SU"})
print(student)
student.pop("Age")
print(student)
student.popitem()
print(student)
del student["isStudent"]
print(student)
student.clear()
print(student)


# person =dict(name="Arun",age=19)
# person.update({"course":["Python",{"marks":92}]})
# print(person)
# print(person["course"][1]["marks"])


# #second
# person ={1:"hello",True:"hey",0:"There",False:"hi","Greetings":"Morning"}
# del person[""]

players = { "Rahul Sharma":45, "Rohit Sharma" : 90 ,"Sachin Tendulkar":150}

for key in players:
    print(key)

for value in players.values():
    print(value)    

for key, value in players.items():
    print(key,value)    

string = "SupermanBatmans"
string=string.lower()
dict ={}
for ch in string:
    if ch in dict:
        dict[ch]+=1
    else :
        dict[ch]=1 
# print(dict)    
for key,value in dict.items() :
    print(key,":",value)      


ascii_dict = {}

for i in range(1, 27):
    ascii_dict[chr(i + 96)] = i

print(ascii_dict)
      