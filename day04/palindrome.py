# Part B - Task 2
# Palindrome Checker

word = input("Enter a word: ")

cleaned_word = word.replace(" ", "").lower()

if cleaned_word == cleaned_word[::-1]:
    print("It is a palindrome")
else:
    print("It is not a palindrome")