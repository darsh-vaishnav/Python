#1.
numbers = {4,2,4,7}
print(numbers)

#2.
number = {1,3,5,7}
if 5 in number:
    print(True)
else:
    print(False)  

#3.
value ={2,4,6}       
value.add(8)
print(value)

#5.
colour = {"red","blue","red","green","blue"}
print(len(colour))

#6.
a = {1,2,3}
b = {3,4,5}
print(a.union(b))

#7.
c = {2,4,6,8}
d = {1,2,3,4}
print(c.intersection(d))

#8.
e={1,2,3,4}
f={3,4,5}
print(e-f)

#10.

numbers = {5, 10, 15, 20}

remove_values = [10, 25]

for value in remove_values:
    numbers.discard(value)

print(numbers)

#11.
student_id1 = {101,102,103,104,105}
student_id2 = {103,104,105,106}

common =student_id1.intersection(student_id2)
print(len(common))

#12.
set1 = {1,2,3,4}
set2 = {3,4,5,6}

common=set1.intersection(set2)
print(set1-common)
print(set2-common)

#13.
group1={"Asha","Ben","Dev"}
group2={"Ben","Cara","Dev","Eli"}
common=group1.union(group2)
print(len(common))

#14.
lan1 = {"Python", "SQL","Git"}
lan2 = {"Python","Git","HTML"}
common=lan1.intersection(lan2)
print(lan1.symmetric_difference(common))

#15.
set1={1,2,3,4}
set2={2,3,5}
set3={3,4,6}
common1=set1.intersection(set2)
common2=set1.intersection(set3)

print(common1.symmetric_difference(common2))