# 1 For loop and range()

number = 5

for i in range(1, 11):
    print(number, "x", i, "=", number * i)


#While loops

i = 1

while i <= 10:
    print("2 x", i, "=", 2 * i)
    i = i + 1


#2 break loop

for i in range(1, 11):
    if i == 5:
        break
    print(i)

#3 contiune 

for i in range(1, 6):
    if i == 3:
        continue
    print(i)


#4 Nested loop

for i in range(1, 4):
    for j in range(1, 3):
        print(i, j)


