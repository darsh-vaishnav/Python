fruits = {"apple", "pear"}
fruits.add("mango")
fruits.add("apple")
print(fruits)  # Contains apple, pear, and mango
fruits.update(["orange", "pear"])

numbers = {10, 20, 30}
numbers.remove(20)
numbers.discard(99)  # No error, even though 99 is missing
print(numbers)       # {10, 30} (order may vary)

numbers = {10,20,30,40,50}
if  10 in numbers:
    numbers.remove(10)
    print(numbers)
else:
    print(numbers)    



# to find the the set is empty or not then use this 
if not fruits:
    print("empty list can't pop()")
if len(fruits)==0:
    print("Empty using length")


A = {1, 2, 3, 4}
B = {3, 4, 5}
print(A | B)
print(A.union(B))
# {1, 2, 3, 4, 5} (order may vary)
print(A & B)
print(A.intersection(B))
# {3, 4} (order may vary)
print(A - B)  # {1, 2} (order may vary)
print(B - A)  # {5} (order may vary)
print(A ^ B)
print(A.symmetric_difference(B))
# {1, 2, 5} (order may vary)