marks = []

for i in range(5):
    mark = int(input(f"Enter marks for subject {i + 1}: "))
    marks.append(mark)

total = sum(marks)
average = total / 5
highest = max(marks)
lowest = min(marks)

print("Marks:", marks)
print("Total:", total)
print("Average:", average)
print("Highest Marks:", highest)
print("Lowest Marks:", lowest)