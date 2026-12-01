# The Change that we can do in the list

# Part 1: Adding elements in the list:
# 1. append():

# numbers = [10, 20, 30]
# numbers.append(40)
# print(numbers)  # [10, 20, 30, 40]

# numbers = [10, 20]
# numbers.append([30, 40])
# print(numbers)
# # [10, 20, [30, 40]]

# 2. insert():

# fruits = ["apple", "mango"]
# fruits.insert(1, "banana")
# print(fruits)
# # ['apple', 'banana', 'mango']

# numbers = [10, 20, 30]
# numbers.insert(3, 40)
# numbers.insert(4,[50,60])
# print(numbers)
# # # [10, 20, 30, 40]

# numbers = [10, 20]

# numbers.extend([30, 40])

# print(numbers)
# # [10, 20, 30, 40]
# a = [1, 2]
# a.append([3, 4])
# print(a)  # [1, 2, [3, 4]]

# b = [1, 2]
# b.extend([3, 4])
# print(b)  # [1, 2, 3, 4]

# numbers = [10, 20, 30,40]  # it removes the first at index if multiple  same values are present  
# x = numbers.insert(1,numbers.append(50))
# print(numbers)


numbers = [10, 20, 30, 40]

del numbers[1:3]

print(numbers)
# [10, 40]