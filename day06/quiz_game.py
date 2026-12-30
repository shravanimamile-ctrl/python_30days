import random

questions = [
    ("What is the capital of India?", "Delhi"),
    ("Which language are we learning?", "Python"),
    ("Which function prints output?", "print"),
    ("What is the data type of 10?", "int"),
    ("Which keyword is used for a loop?", "for"),
    ("Which operator checks equality?", "=="),
    ("Which function takes user input?", "input"),
    ("Which data type stores True or False?", "bool"),
    ("Which keyword stops a loop?", "break"),
    ("What is the extension of Python files?", ".py")
]

def play_quiz():
    score = 0
    quiz_questions = questions.copy()
    random.shuffle(quiz_questions)

    print("\nWelcome to Python Quiz Game!")
    print("Answer all 10 questions.\n")

    for question, answer in quiz_questions:
        print(question)
        user_answer = input("Your answer: ").strip()

        if user_answer.lower() == answer.lower():
            print("Correct!\n")
            score += 1
        else:
            print("Wrong! Correct answer:", answer, "\n")

    total = len(quiz_questions)
    percentage = (score / total) * 100

    print("Quiz Completed!")
    print("Your Score:", score, "/", total)
    print("Percentage:", percentage, "%")

    if percentage >= 80:
        print("Excellent!")
    elif percentage >= 50:
        print("Good job!")
    else:
        print("Keep practising!")

while True:
    play_quiz()

    again = input("\nPlay again? (y/n): ").strip().lower()

    if again != "y":
        print("Thank you for playing!")
        break