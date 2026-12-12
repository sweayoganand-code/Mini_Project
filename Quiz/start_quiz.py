
from questions import questions

def start_quiz():

    score = 0

    for i, q in enumerate(questions, start=1):

        print("\nQuestion:", i)
        print(q["question"])

        for j, option in enumerate(q["options"], start=1):
            print(j, ".", option)

        answer = input("Enter your answer: ")

        if int(answer) == q["answer"]:
            print("Correct Answer! ✅")
            score += 1
        else:
            print("Wrong Answer! ❌")

    print("\nQuiz Completed! 🎉")
    print("Your Score:", score, "/", len(questions))

start_quiz()
