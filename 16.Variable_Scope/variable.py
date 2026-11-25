# #1.
# def display():
#     city = "Ahmedabad"
#     print(city)

# display()

# #2
# school = "Coding Gita"

# def display():
#     print(school)

# display()

# # 3
# if True:
#     name = "Darsh"

# print(name)

# 4.
for number in range(1, 6):
    print(number)

print("After loop:", number)

# #5.
# Scope: Tells where a variable can be accessed.,Related to accessibility. ,Example: Local and global scope.	      
# Lifetime:  Tells how long a variable exists.,Related to existence. , Example: A local variable exists during function execution.

# 6
value = 100

def test():
    value = 200
    print(value)

test()
print(value)#200 ,100

#7
clicks = 0
def click():
    global clicks
    clicks += 1

click()
print(clicks)

# #8
# name = "Asha"

# def show():
#     print(name)
#     name = "Ravi"

# show()
# Here it gives the  UnboundLocalError so it can craete the Python treats name as a local variable throughout the function.

# # 9.
# def outer():
#     message = "Hello from outer"
#     def inner():
#         print(message)
#     inner()
# outer()

# # 10.
# def create_list():
#     numbers = [10, 20, 30]
#     return numbers
# result = create_list()
# print("Original:", result)
# result.append(40)
# print("Modified:", result)

# # 11.
# def make_counter():
#     count = 0
#     def increment():
#         nonlocal count
#         count += 1
#         return count
#     return increment
# counter = make_counter()
# print(counter())
# print(counter())
# print(counter())

# # 12
# x = 1

# def outer():
#     x = 2
#     def inner():
#         x = 3
#         print(x)
#     inner()
#     print(x)
# outer()
# print(x) #3 2 1

# # 13
# for i in range(3):
#     print(i)

# print("Outside:", i)

#14
def outer():
    message = "Python is easy"
    def inner():
        print(message)
    return inner
result = outer()
result()

# # 15
# list , str  and the sum is avoided because:
# list creates the number.
# str creates the text .
# and the sum counts the total.