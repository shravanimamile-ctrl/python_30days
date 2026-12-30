# Part B - Task 1
# Ticket Price Calculator

age = int(input("Enter your age: "))

if age < 0:
    print("Invalid age")

elif age < 5:
    print("Ticket Price: Free")

elif age >= 5 and age <= 17:
    print("Ticket Price: 50")

elif age >= 18 and age <= 59:
    print("Ticket Price: 100")

else:
    print("Ticket Price: 60")