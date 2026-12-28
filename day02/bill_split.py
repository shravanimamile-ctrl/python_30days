bill = float(input("Enter total bill: "))
tip = float(input("Enter tip percentage: "))
people = int(input("Enter number of people: "))

total = bill + (bill * tip / 100)
share = total / people

print("Total Bill:", total)
print("Each Person Pays:", share)