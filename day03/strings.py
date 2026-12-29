# 1. Indexing
name = "Shravani"

print("Indexing:")
print(name[0])
print(name[1])
print(name[2])

# 2. Negative Indexing
print("Negative Indexing:")
print(name[-1])
print(name[-2])

# 3. Slicing
print("Slicing:")
print(name[0:4])
print(name[2:6])
print(name[:5])
print(name[3:])
print(name[::-1])

# 4. String Methods
print("String Methods:")

student = "  Shravani Mamile  "

print(student.upper())
print(student.lower())
print(student.strip())

text = "I love Python"
print(text.replace("Python", "Coding"))

email = "shravani@gmail.com"
print(email.split("@"))

words = ["Hello", "Shravani"]
print(" ".join(words))

sentence = "I love Python. Python is easy."
print(sentence.find("Python"))
print(sentence.count("Python"))

# 5. f-Strings
print("f-Strings:")

name = "Shravani"
age = 21
city = "Pune"

print(f"My name is {name}")
print(f"I am {age} years old")
print(f"I live in {city}")

# 6. Number Formatting
print("Number Formatting:")

price = 125.5678
print(f"Price: {price:.2f}")

# 7. Strings are Immutable
print("String Immutability:")

word = "Python"

# Strings cannot be changed directly
# Create a new string instead
new_word = "J" + word[1:]

print(word)
print(new_word)

