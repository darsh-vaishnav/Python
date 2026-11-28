
# 1. 
add = lambda a, b: a + b
print(" Sum:", add(10, 20))

# 2. 
square = lambda n: n ** 2
print("Square:", square(6))

# 3.
cube = lambda n: n ** 3
print("Cube:", cube(3))

# 4. 
even_odd = lambda n: "Even" if n % 2 == 0 else "Odd"
print("Even or Odd:", even_odd(7))

# 5.
greater = lambda a, b: a if a > b else b
print("Greater Number:", greater(45, 32))

# 6.
celsius_to_fahrenheit = lambda c: (c * 9 / 5) + 32
print("Fahrenheit:", celsius_to_fahrenheit(25))

# 7. 
string_length = lambda text: len(text)
print("String Length:", string_length("Python"))

# 8.
uppercase = lambda text: text.upper()
print("Uppercase:", uppercase("hello world"))

# 9.
last_character = lambda text: text[-1]
print("Last Character:", last_character("Coding"))

# 10.
final_price = lambda price, discount: price - (price * discount / 100)
print("Final Price:", final_price(1000, 10))