# Pattern 1: Pyramid

for i in range(1, 6):
    for j in range(i):
        print("*", end=" ")
    print()


# Pattern 2: Inverted Pyramid

for i in range(5, 0, -1):
    for j in range(i):
        print("*", end=" ")
    print()


# Pattern 3: Number Triangle

for i in range(1, 6):
    for j in range(1, i + 1):
        print(j, end=" ")
    print()