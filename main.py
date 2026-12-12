
from questions import questions
from start_quiz import start_quiz
from check_answer import check_answer
from Calculate_score import calculate_score
from Show_result import show_result
from Replay_quiz import replay_quiz


def main():

    print("===== WELCOME TO QUIZ APP =====")

    while True:

        score = 0

        for i, q in enumerate(questions, start=1):

            print("\nQuestion:", i)
            print(q["question"])

            for j, option in enumerate(q["options"], start=1):
                print(j, ".", option)

            user_choice = input("Enter your answer: ")

            result = check_answer(
                user_choice,
                q["answer"]
            )

            score = calculate_score(score, result)

        show_result(len(questions), score)

        if replay_quiz():
            continue
        else:
            break


if __name__ == "__main__":
    main()
