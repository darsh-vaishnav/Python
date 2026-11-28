#1.
def even_position_sum(n):
    if n == 0:
          return 0
    last =  n%10
    remaining = n//10

    if remaining == 0:
         return 0
    return last + even_position_sum(remaining//10)

num = 583246
print(even_position_sum(num))


#2.
def reverse(n,rem=0):
     if n== 0:
          return rem
     last = n%10
     rem = rem*10+last
     return reverse (n//10,rem)
num=4827
print(reverse(num))

# 3.
def is_palindrome(s, start, end):
    if start >= end:
        return True

    if s[start] != s[end]:
        return False

    return is_palindrome(s, start + 1, end - 1)


word = "level"
print(is_palindrome(word, 0, len(word) - 1))