numbers = [10, 50, 30, 80, 60, 80]

largest = None
second_largest = None

for number in numbers:
    if largest is None or number > largest:
        second_largest = largest
        largest = number

    elif number != largest and (
        second_largest is None or number > second_largest
    ):
        second_largest = number

if second_largest is None:
    print("Second largest number not found")
else:
    print("Second largest number:", second_largest)