
def replay_quiz():

    choice = input("\nDo you want to play again? (yes/no): ")

    if choice.lower() == "yes":
        return True

    elif choice.lower() == "no":
        print("Thank you for playing!")
        return False

    else:
        print("Invalid choice! Please enter yes or no.")
        return replay_quiz()
