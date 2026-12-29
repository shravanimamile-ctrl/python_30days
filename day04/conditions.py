# DAY 4 - CONDITIONS

# 1. IF, ELIF, ELSE

marks = 85

if marks >= 90:
    print("Grade A")
elif marks >= 80:
    print("Grade B")
elif marks >= 70:
    print("Grade C")
else:
    print("Grade D")


# 2. NESTED IF

age = 21

if age >= 18:
    print("You are eligible")
    if age >= 21:
        print("You are above 21")
else:
    print("You are not eligible")


# 3. COMPARISON OPERATORS

a = 10
b = 5

print(a == b)
print(a != b)
print(a > b)
print(a < b)
print(a >= b)
print(a <= b)


# 4. LOGICAL OPERATORS

age = 22
has_id = True

print(age >= 18 and has_id == True)
print(age >= 18 or has_id == False)
print(not has_id)


# 5. TRUTHY AND FALSY VALUES

name = "Shravani"

if name:
    print("Name is available")
else:
    print("Name is empty")

value = 0

if value:
    print("Value is True")
else:
    print("Value is False")