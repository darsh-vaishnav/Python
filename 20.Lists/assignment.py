#1.
number = [12,7,19,4,25]

print("First:",number[0])
print("Last:",number[-1])   

#2.
colours = ["red","blue","green","yellow"]
print("colour:",colours[2])

#3.
food = ["bread","rice","pasta","Soup","Salad"]
print("Food :",food[3])

#4.
score =[60 ,75 ,80 ,90]
score[1]= 85
print(score)

#5.
numbers = [3 ,6, 9, 12, 15, 18]
print(numbers[0:3])

#6.
alphabet = ["a","b","c","d","e"]
print(alphabet[2:])

#7.
numbe = [2,4,6,8,10,12,14]
print(numbe[0::2])

#8.
name = ["p","y","t","h","o"]
print(name[::-1])

#9.
number=[5,10,15]
number.append(20)
print(number)

#10.
num = [1,2,3]
num.extend([4,5])
print(num)

#11.
nume = [4,2,4,7,4,9]
print(nume.count(4))

#12.
numbr = [8,3,10,1,6]
numbr.sort()
print(numbr)

#13.
matrix=[
    [11,12,13],
    [21,22,23]
]
print(matrix[1][0])

#14.
matri = [
    [1,2,3],
    [4,5,6]
]
for row in matri:
    total =0
    for num in row:
        total = total+num
    print(total)

#15.
mat1 = [
    [1,2],
    [3,4]
]    
mat2 =[
    [5,6],
    [7,8]
]
result = []
for i in range (2):
    row =[]
    for j in range(2):
        sum = mat1[i][j]+mat2[i][j]
        row.append(sum)
    result.append(row)
for row in result:
    for num in row:
        print(num,end=" ")
    print()            