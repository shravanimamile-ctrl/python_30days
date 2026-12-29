# DAY 4 - STRETCH TASK
# Electricity Bill Calculator

units = int(input("Enter electricity units: "))

if units < 0:
    print("Invalid units")

elif units <= 100:
    bill = units * 3
    print("Electricity Bill:", bill)

elif units <= 200:
    bill = (100 * 3) + (units - 100) * 5
    print("Electricity Bill:", bill)

elif units <= 300:
    bill = (100 * 3) + (100 * 5) + (units - 200) * 7
    print("Electricity Bill:", bill)

else:
    bill = (100 * 3) + (100 * 5) + (100 * 7) + (units - 300) * 10
    print("Electricity Bill:", bill)