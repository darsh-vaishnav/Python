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

# numbers = [10, 20, 30, 40]

# last_value = numbers.pop()
# print(last_value)  # 40
# print(numbers)     # [10, 20, 30]

# removed_value = numbers.pop(1)
# print(removed_value)  # 20
# print(numbers)        # [10, 30]

# str ="Hello World "
# print(str[-1:-10:-1])


# # Part 2: Removing and checking elements in a list

# # 3. remove(x): removes the first matching value
# items = [1, 5, 2, 5, 3]
# items.remove(5)
# print("remove:", items)  # [1, 2, 5, 3]

# # 4. pop(i): removes and returns the value at index i
# items = [10, 20, 30]
# removed_item = items.pop(1)
# print("pop(1):", removed_item)  # 20
# print(items)  # [10, 30]

# # pop() without an index removes and returns the last value
# items = [10, 20, 30]
# last_item = items.pop()
# print("pop():", last_item)  # 30
# print(items)  # [10, 20]

# # 5. clear(): removes every element
# items = [10, 20, 30]
# items.clear()
# print("clear:", items)  # []

# # 6. index(x): returns the index of the first matching value
# items = [10, 20, 30, 20]
# print("index:", items.index(20))  # 1

# # 7. count(x): counts how many times a value appears
# items = [10, 20, 20, 30, 20]
# print("count:", items.count(20))  # 3

# # 8. sort(): sorts the original list in ascending order
# items = [30, 10, 20]
# items.sort()
# print("sort:", items)  # [10, 20, 30]

# # 9. reverse(): reverses the original list
# items = [10, 20, 30]
# items.reverse()
# print("reverse:", items)  # [30, 20, 10]


# 4.4 Nested Lists


# matrix = [
#     [1, 2, 3],
#     [4, 5, 6],
#     [7, 8, 9]
# ]

# matrix[1][1] = 50

# print(matrix)
# # [[1, 2, 3], [4, 50, 6], [7, 8, 9]]

# print(matrix[0])     # [1, 2, 3]
# print(matrix[1])     # [4, 5, 6]
# print(matrix[0][0])  # 1
# print(matrix[1][2])  # 6
# print(matrix[2][1])  # 8

# for row in matrix:
#     for value in row:
#         print(value)

marks = [
    [1,2,3],
    [4,5,6],
    [7,8,9]
]

# student1_average = sum(marks[0]) / len(marks[0])
# print("Student 1 Average:", student1_average) 


# student2_average = sum(marks[1]) / len(marks[1])
# print("Student 2 Average:", student2_average)


# student3_average = sum(marks[2]) / len(marks[2])
# print("Student 3 Average:", student3_average)

# for row in marks:
#     row += [sum(row) / len(row)] 
#     for value in row:
#         print(value, end=" ")
#     print()    

# for column in range(len(marks[0])):
#     column_sum=0
#     for row in marks:
#         column_sum += row[column]
#     print(f"Sum of column {column}: {column_sum}")

# for i in range (len(marks)):
#     for j in range(len(marks[i])):
#         print(marks[i][j], end=" ")
#     print()  
    

# for j in range (len(marks)):
#     for i in range(len(marks[j])):
#         print(marks[i][j], end=" ")
#     print()  

for j in range (len(marks)):
    if j%2==0:
        for i in range (0,len(marks[0])):
            print(marks[i][j])
    else:
        for i in range (len(marks[0]),0):
            print(marks[i][j])    
print(marks[i],end=" ")
# # 1. 

# numbers = [10, 20, 30, 40, 50]

# print("First element:", numbers[0])
# print("Last element:", numbers[-1])


# # 2. 

# names = ["Darsh", "Mohit", "Krish", "Tarang", "Rahul"]

# names[1] = "Amit"

# print(names)


# # 3. 

# numbers = [10, 20, 30, 40, 50]

# for num in numbers:
#     print(num)


# # 4. 

# numbers = [10, 20, 30]

# numbers.append(40)
# print("After append:", numbers)

# numbers.insert(1, 15)
# print("After insert:", numbers)

# numbers.extend([50, 60])
# print("After extend:", numbers)


# # 5. 

# numbers = [10, 20, 30, 40, 50]

# numbers.remove(30)
# print("After remove:", numbers)

# numbers.pop()
# print("After pop:", numbers)


# # 6. 

# numbers = [10, 20, 30, 40, 50]

# if 30 in numbers:
#     print("30 exists in the list")
# else:
#     print("30 does not exist in the list")


# # 7. 

# numbers = [10, 20, 30, 40, 50]

# print("Length:", len(numbers))


# # 8.

# numbers = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]

# print(numbers[0:5])


# # 9. 
# numbers = [10, 20, 30, 40, 50, 60, 70, 80]

# print(numbers[::2])

# # 10.

# numbers = [10, 20, 30, 40, 50]

# reversed_numbers = numbers[::-1]

# print("Original list:", numbers)
# print("Reversed list:", reversed_numbers)

#10.
numbers = [10, 20, 30, 40, 50]

reversed_list = numbers[::-1]

print("Original List:", numbers)
print("Reversed List:", reversed_list)

#11.
numbers = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

print(numbers[1][1])

#12.
numbers = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

for i in range(3):
    for j in range(3):
        print(numbers[i][j], end=" ")
    print()

#13.
matrix = [
    [1, 2],
    [3, 4]
]

total = 0

for i in range(2):
    for j in range(2):
        total = total + matrix[i][j]

print("Sum:", total)

#14.
matrix1 = [
    [1, 2],
    [3, 4]
]

matrix2 = [
    [5, 6],
    [7, 8]
]

result = []

for i in range(2):
    row = []

    for j in range(2):
        value = matrix1[i][j] + matrix2[i][j]
        row.append(value)

    result.append(row)

for i in range(2):
    for j in range(2):
        print(result[i][j], end=" ")
    print()
