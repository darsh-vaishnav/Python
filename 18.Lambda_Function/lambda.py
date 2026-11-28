# check = lambda n: "Even" if n % 2 == 0 else "Odd"

# print(check(8))
# print(check(7))


# greater = lambda a:"Positive" if a>0 else "Negative" if a<0 else "Zero"

# print(greater(9))
# print(greater(0))
# print(greater(-9))

# words = ["apple", "kiwi", "banana", "fig"]

# result = sorted(words, key=lambda word: len(word))

# print(result)

# words = ["apple", "kiwi", "banana", "fig"]

# result = sorted(
#     words, 
#     key=lambda word: len(word),
#     reverse=True)

# print(result)

# word = "python"

# result = map(lambda ch: ch.upper(), word)

# print("".join(result))



# word = "education"
# result = filter(lambda ch: ch in "aeiou", word)
# print("".join(result))

#1.
multiply = lambda a, b: a * b
print("product:", multiply(10, 20))

#2.
cube = lambda n : n**3
print(cube(3))

#3.
number = lambda n: "Positive" if n>0 else "Negative" if n<0 else "Zero"
print(number(0))

#4.
number = lambda a , b:"A is Smaller" if b>a else "B is smaller"
print(number(24,5))

#5.
area = lambda a,b: a*b
print("Area of rectangle :",area(4,5))

#6.
lowercase = lambda text: text.lower()
print(lowercase("PYTHON"))

#7.
word = lambda ch:ch.lower()in "aeiou"
print(word("a"))

# 8.
word="coding"
result=map(lambda ch: ch.upper(),word)
print("".join(result))

#9.
word="programming"
result=filter(lambda ch :ch in "aeiou",word)
print("".join(result))