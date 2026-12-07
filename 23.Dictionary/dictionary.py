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

#7.
# identity = {'name': 'Arun', 'age': 20}
# remove =identity.pop("city")
# print(remove)










a = [[1, 2], [3, 4]]

for row in a:
    for value in row:
        print(value)












# person =dict(name="Arun",age=19)
# person.update({"course":["Python",{"marks":92}]})
# print(person)
# print(person["course"][1]["marks"])


# #second
# person ={1:"hello",True:"hey",0:"There",False:"hi","Greetings":"Morning"}
# del person[""]