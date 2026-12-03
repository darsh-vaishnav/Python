# # numbers, *nu = 10,20,30
# # print(numbers,nu)
# def fun (first,*second,third):
#     print(first,second,third)

# fun(10,20,30,40,50)
# # numers,*num,    

# numbers = (10, 20, 30, 40, 50, 60)

# print(numbers[-1:0:-1])   

# Practice Question 

#1.
numbers = (1,2,3,4,5)
print(numbers)

#2.
my_info =("Darsh",19,"Junagadh")
print(my_info[0])
print(my_info[1])
print(my_info[2])

#3.
fruits = ("Apple", "Gauvav","Mango","Banana","Watermelon","Grapes")
print(fruits[0])
print(fruits[2])
print(fruits[-1])

# 4.
numbers = (1,2,3,4,5,6,7,8,9,10)
print(numbers[2:7])

#5
print(numbers[::-1])

#6.
first =(10,20)
second=(30,40)
result = first+second
print(result)

#7.
operator =(1,2,3)
result=operator*3
print(result)

#8.
marks =(45,55,50,60,46)
print(50 in marks)
print(50 not in marks)

#9.
numbers=(10,20,30,10,30,10)
print(numbers.count(10))

#10.
marks = (70, 80, 90, 100)

print(min(marks))  
print(max(marks))  
print(sum(marks))  

#11.
fruits = ("Apple", "Banana", "Mango", "Orange")

for fruit in fruits:
    print(fruit)

#12.
my_tuple = ("Python",)

print(my_tuple)
print(type(my_tuple))

#13.
# numbers = (10, 20, 30)

# numbers[1] = 50

# print(numbers)
# TypeError: 'tuple' object does not support item assignment

# 14.
person = ("Darsh", 18, 85)

name, age, marks = person

print("Name:", name)
print("Age:", age)
print("Marks:", marks)

#15.
a = 10
b = 20

a, b = b, a

print("a =", a)
print("b =", b)

