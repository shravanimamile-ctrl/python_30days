
#list methods

fruits = ["apple", "banana", "mango"]

# append() - Add item at the end
fruits.append("orange")
print("Append:", fruits)

# insert() - Add item at a specific position
fruits.insert(1, "grapes")
print("Insert:", fruits)

# remove() - Remove a specific item
fruits.remove("banana")
print("Remove:", fruits)

# pop() - Remove the last item
fruits.pop()
print("Pop:", fruits)

# sort() - Arrange in alphabetical order
fruits.sort()
print("Sort:", fruits)

# reverse() - Reverse the list
fruits.reverse()
print("Reverse:", fruits)


#looing over lists

fruits = ["apple", "banana", "mango"]

for fruit in fruits:
    print(fruit)


#list functions

numbers = [10, 20, 30, 40, 50]

print("Length:", len(numbers))
print("Minimum:", min(numbers))
print("Maximum:", max(numbers))
print("Sum:", sum(numbers))

# in for membersip

fruits = ["apple", "banana", "mango"]

print("apple" in fruits)
print("orange" in fruits)



