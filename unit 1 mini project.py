# Python Pioneer - Interactive Python Trivia Game

def ask_question(question, options, correct_answer):
    """Display a question, get the user's answer, and return whether it is correct."""
    print("\n" + question)
    for option in options:
        print(option)

    answer = input("Enter your answer (A/B/C/D): ").strip().upper()

    if answer == correct_answer:
        print("Correct!")
        return True
    elif answer in ["A", "B", "C", "D"]:
        print(f"Incorrect. The right answer was {correct_answer}.")
        return False
    else:
        print(f"Invalid choice. The right answer was {correct_answer}.")
        return False


def play_game(name):
    # Store quiz questions, options, and correct answers.
    questions = [
        (
            "1. Who created Python?",
            ["A. James Gosling", "B. Guido van Rossum",
             "C. Dennis Ritchie", "D. Bjarne Stroustrup"],
            "B"
        ),
        (
            "2. In which year was Python first released?",
            ["A. 1989", "B. 1991", "C. 1995", "D. 2000"],
            "B"
        ),
        (
            "3. Which of these is a major feature of Python?",
            ["A. Complex syntax", "B. Platform dependency",
             "C. Readable and simple syntax", "D. No libraries"],
            "C"
        ),
        (
            "4. Which function is used to display output in Python?",
            ["A. display()", "B. output()", "C. print()", "D. show()"],
            "C"
        ),
        (
            "5. Which data type is used for whole numbers?",
            ["A. str", "B. float", "C. int", "D. list"],
            "C"
        ),
        (
            "6. Which operator is used for equality comparison?",
            ["A. =", "B. ==", "C. +=", "D. !="],
            "B"
        ),
        (
            "7. Which keyword is used for a conditional statement?",
            ["A. if", "B. loop", "C. repeat", "D. check"],
            "A"
        ),
        (
            "8. Which loop is commonly used to iterate over a sequence?",
            ["A. if", "B. for", "C. switch", "D. case"],
            "B"
        ),
        (
            "9. Which function is used to take input from the user?",
            ["A. scan()", "B. read()", "C. input()", "D. get()"],
            "C"
        ),
        (
            "10. Which symbol starts a single-line comment in Python?",
            ["A. //", "B. <!--", "C. #", "D. **"],
            "C"
        ),
    ]

    score = 0
    print(f"\nWelcome, {name}! Let's start the Python Pioneer Trivia Game.")

    # Ask every question and update the score for correct answers.
    for question, options, correct_answer in questions:
        if ask_question(question, options, correct_answer):
            score += 1

    # Give feedback based on the final score.
    print("\n--- Quiz Complete ---")
    print(f"{name}, your final score is {score}/{len(questions)}.")

    if score >= 9:
        print("Excellent job!")
    elif score >= 6:
        print("Good effort!")
    else:
        print("You need more practice.")

    return score


def main():
    # Welcome the user and explain the game.
    print("=" * 45)
    print("       PYTHON PIONEER TRIVIA GAME")
    print("=" * 45)
    print("Answer each multiple-choice question.")
    print("Enter A, B, C, or D for your answer.")

    # Store the user's name as a string.
    name = input("\nEnter your name: ").strip()

    # Keep the game running until the user chooses to stop.
    while True:
        play_game(name)

        again = input("\nWould you like to play again? (yes/no): ").strip().lower()

        if again == "yes":
            print("\nStarting a new game...")
            continue
        elif again == "no":
            print("\nThanks for playing the Python Pioneer Trivia Game!")
            break
        else:
            print("\nInvalid choice. The game will now end.")
            break


if __name__ == "__main__":
    main()
