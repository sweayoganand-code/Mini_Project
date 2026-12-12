
def show_result(total_questions, score):

    incorrect = total_questions - score

    percentage = (score / total_questions) * 100

    print("\n========== QUIZ RESULT ==========")

    print("Total Questions:", total_questions)

    print("Correct Answers:", score)

    print("Incorrect Answers:", incorrect)

    print("Final Score:", score, "/", total_questions)

    print("Percentage:", percentage, "%")

    print("=================================")
