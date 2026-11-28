
# 1. 
def print_message(message, n):
    if n == 0:
        return

    print(message)
    print_message(message, n - 1)


# 2.
def print_even(n):
    if n < 2:
        return

    print_even(n - 2)
    print(n, end=" ")


# 3. 
def sum_odd(n):
    if n < 1:
        return 0

    if n % 2 == 0:
        return sum_odd(n - 1)

    return n + sum_odd(n - 2)


# 4. 
def count_digit(number, target):
    if number == 0:
        if target == 0:
            return 1
        return 0

    if number % 10 == target:
        return 1 + count_digit(number // 10, target)

    return count_digit(number // 10, target)


# 5.
def product_digits(n):
    if n < 10:
        return n

    return (n % 10) * product_digits(n // 10)


# 6. 
def first_digit(n):
    if n < 10:
        return n

    return first_digit(n // 10)


# 7. 
def contains_digit(number, target):
    if number == 0:
        return target == 0

    if number % 10 == target:
        return True

    return contains_digit(number // 10, target)


# 8. 
def string_length(text):
    if text == "":
        return 0

    return 1 + string_length(text[1:])


# 9. 
def count_vowels(text):
    if text == "":
        return 0

    if text[0] in "aeiou":
        return 1 + count_vowels(text[1:])

    return count_vowels(text[1:])


# 10. 
def is_palindrome(word):
    def check(left, right):
        if left >= right:
            return True

        if word[left] != word[right]:
            return False

        return check(left + 1, right - 1)

    return check(0, len(word) - 1)


