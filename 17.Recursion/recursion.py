#1.
# def show(2):
#     if n == 0:
#         print("Stop")
#         return

#     print(2)
#     show(2 - 1)
#     print(2)

# show(2)

# def show(1):
#     if n == 0:
#         print("Stop")
#         return

#     print(1)
#     show(1 - 1)
#     print()

# show(2)
# def show(0):
#     if n == 0:
#         print("Stop")
#         return

#     print(0)
#     show(0 - 1)
#     print(0)

# show(2)

##2 

# def total(n):
#     if n == 0:
#         return 0

#     return n + total(n - 1) 

# here these is base case
# if n == 0:
#     return 0    
# # The base case stops recursion when n becomes 0. It returns 0 without calling the function again. This prevents infinite recursion and allows the previous function calls to return their results.
# total(3) =3 + total(2)
# total(2)  =2 + total(1)
# total(1) =1 + total(0)
# total(0) = 0  # Base case

# 3.
# def count(n):
#     if n == 0:
#         return

#     count(n + 1) -> Here this is the incorrect line
# because if have to perform the recursion then we have to decrese the number like 2,1,0 but here "n+1"condition is incorrect.

# 4
# def answer(n):
#     if n == 0:
#         return 0
#     n + answer(n - 1)
# print(answer(3))

# answer(3)	  =>  3 + answer(2)
# answer(2)	 =>   2 + answer(1)
# answer(1)	 =>   1 + answer(0)
# answer(0)	 =>  Returns 0 (base case)
# After reaching the base case, Python calculates the expressions, but none of them are returned.

# #5
# def countdown(n):
#     if n==0:
#         print("Done")
#         return
#     print(n)
#     countdown(n-1)
# countdown(3)

# #3
# #2
# #1
# #Done

# #6.
# def countdown_up(n):
#     if n == 0:
#         return

#     countdown_up(n-1)
#     print(n)
# countdown_up(4)

# #7.
# def sum_to(n):
#     if n == 0:       # Base case
#         return 0

#     return n + sum_to(n - 1)  # Recursive call

# print(sum_to(5))
# print(sum_to(0))

# #8.
# def factorial(n):
#     if n == 0 :
#         return 0

#     return n * factorial(n-1)
# print(factorial(4))  # 24
# print(factorial(0))  # 1

# #9.
# def digit_sum(n):
#     if n < 10:
#         return n
#     return n%10 + digit_sum(n//10)
# print(digit_sum(583))  # 16
# print(digit_sum(7))    # 7
# print(digit_sum(0))    # 0

# # 10
# def power(a, n):
#     if n == 0:
#         return 1

#     return a * power(a, n - 1)

# print(power(2, 5))  # 32
# print(power(9, 0))  # 1
# print(power(3, 1))  # 3

# #11.
# def count_digits(n):
#     if n < 10:    #
#         return n
#     return 1 + count_digits(n//10)
# print(count_digits(5382))  # 4
# print(count_digits(6))     # 1
# print(count_digits(0))     # 1

# #12
# def reverse_text(text):
#     if text == "":          
#         return ""

#     return reverse_text(text[1:]) + text[0] 


# print(reverse_text("cat"))
# print(reverse_text("a"))
# print(reverse_text(""))

# #13
# def fibonacci(n):
#     if n == 0:
#         return 0
#     if n == 1:
#         return 1

#     return fibonacci(n - 1) + fibonacci(n - 2)

# print(fibonacci(6))

# # 14
# def max_digit(n):
#     if n < 10:                 # Base case
#         return n

#     last_digit = n % 10
#     remaining_max = max_digit(n // 10)

#     if last_digit > remaining_max:
#         return last_digit
#     else:
#         return remaining_max


# print(max_digit(4729))
# print(max_digit(555))
# print(max_digit(0))

# #15.
# def mystery(n):
#     if n <= 1:
#         return n

#     return mystery(n - 1) + mystery(n - 2)
# on returning the (mystery(4))

# case 1:
# def mystery(4):
#     if n <= 1:
#         return n

#     return mystery(4 - 1) + mystery(4 - 2)#5

# case 2
# def mystery(3):
#     if n <= 1:
#         return n

#     return mystery(3 - 1) + mystery(3 - 2)

# # 16.
# def factorial(n):
#     if n == 0:
#         return 0  #==> here is the error because it starts from the 1 and do not starts from 0.

#     return n * factorial(n - 1)
# print(factorial(4))

#correct code
# def factorial(n):
#     if n == 0:
#         return 1

#     return n * factorial(n - 1)
# print(factorial(4))

# #17.
# def stop_at_zero(n):
#     if n == 0:
#         return

#     stop_at_zero(n)  ## ==> here is the error if we have to start from the 5 then we have to firstly print the 5 and then we have to   p                      print the decreasing order of it 

# # this is correct code
# def stop_at_zero(n):
#     if n == 0:
#         return

#     print(n)
#     stop_at_zero(n - 1)

# stop_at_zero(5)    


# # 18.
# If a recursive function makes too many nested calls, it may exceed Python's recursion limit and stop executing, resulting in a RecursionError.

# A loop may be a better choice for a very large counting task because:
# 1. Loops do not create a new function call for every iteration.
# 2. They use less memory than deep recursion.
# 3. They avoid hitting Python's recursion limit.

# def lab3(n):
#     if n==0:
#       return 0
#     lab3(n-1)
#     print(n)

# lab3(5)

# count = 0  # Global variable

# def lab3(n):
#     global count
#     count += 1

#     if n == 0:
#         return 0

#     lab3(n - 1)
#     print(n)

# lab3(5)

# print("Total function calls:", count)







count=0

def fun(n,count):
    if n==count:
        return
    count += 1
    print(count)
    fun(n,count)
fun(4,0)    













