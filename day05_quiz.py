
from studybuddy.chains import make_quiz

quiz = make_quiz("Prompt Templates")

score = 0

print("\n===== STUDYBUDDY QUIZ =====")

for i, q in enumerate(quiz.questions, start=1):

    print(f"\nQuestion {i}: {q.question}")

    for index, option in enumerate(q.options):
        print(f"{index + 1}. {option}")

    answer = int(input("Enter your answer (1-4): "))

    user_index = answer - 1

    if user_index == q.correct_index:
        print("Correct!")
        score += 1
    else:
        print("Wrong!")
        print("Correct answer:", q.options[q.correct_index])

print("\n===== FINAL RESULT =====")
print("Your score:", score, "/", len(quiz.questions))
