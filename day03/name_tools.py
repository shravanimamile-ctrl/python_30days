full_name = input("Enter your full name: ")

print("Uppercase:", full_name.upper())
print("Lowercase:", full_name.lower())
print("Title Case:", full_name.title())
print("Reversed:", full_name[::-1])

initials = ""

for name in full_name.split():
    initials = initials + name[0].upper()

print("Initials:", initials)