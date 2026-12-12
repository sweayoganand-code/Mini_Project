
def check_answer(user_answer, correct_answer):

    if user_answer == correct_answer:
        print("Correct Answer! 🎉")
        return True

    else:
        print("Wrong Answer! ❌")
        print("Correct Answer is:", correct_answer)
        return False
