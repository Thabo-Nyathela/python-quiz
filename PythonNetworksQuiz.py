
play_again = "YES"

while play_again.upper() == "YES":
    try:
        print("================================")
        print("    Python Quiz")
        print("================================")

        # Set score to zero
        score = 0

        # Question 1
        print("\nQuestion 1")
        print("What does CPU stand for? ")
        print("A. Central Processing Unit")
        print("B. Computer Personal Unit")
        print("C. Central Program Utility")
        print("D. Computer Processing User")

        answer = input("Enter your answer: ").strip().upper()

        if answer == "A":
            print("Correct ✅")
            score += 1
        else:
            print("Wrong ❌")
            print("The correct answer is A.")

        # Question 2
        print("\nQuestion 2")
        print("What programming language are we using?")
        print("A. Java")
        print("B. C++")
        print("C. Python")
        print("D. C#")

        answer = input("Enter your answer: ").strip().upper()

        if answer == "C":
            print("Correct ✅")
            score += 1
        else:
            print("Wrong ❌")
            print("The correct answer is C.")

        # Question 3
        print("\nQuestion 3")
        print("What does RAM stand for?")
        print("A. Read Access Memory")
        print("B. Random Access Memory")
        print("C. Rapid Access Machine")
        print("D. Run Access Memory")

        answer = input("Enter your answer: ").strip().upper()

        if answer == "B":
            print("Correct ✅")
            score += 1
        else:
            print("Wrong ❌")
            print("The correct answer is B.")

        # Question 4
        print("\nQuestion 4")
        print("Which one is a database management system?")
        print("A. SQL Server")
        print("B. Python")
        print("C. HTML")
        print("D. CSS")

        answer = input("Enter your answer: ").strip().upper()

        if answer == "A":
            print("Correct ✅")
            score += 1
        else:
            print("Wrong ❌")
            print("The correct answer is A.")

        # Question 5
        print("\nQuestion 5")
        print("What does OOP stand for?")
        print("A. Online Object Programming")
        print("B. Operating Object Program")
        print("C. Object-Oriented Programming")
        print("D. Object Operation Process")

        answer = input("Enter your answer: ").strip().upper()

        if answer == "C":
            print("Correct ✅")
            score += 1
        else:
            print("Wrong ❌")
            print("The correct answer is C.")

        print("\n================================")
        print("        FINAL SCORE    ")
        print("==================================")

        print("You scored", score, "out of 5.")

        percentage = (score / 5) * 100

        print("Your percentage is:", percentage, "%")

        if percentage >= 80:
            print("Excellent work! 🎉")
        elif percentage >= 50:
            print("Good job! 👍")
        else:
            print("Keep practicing! 💪")

        play_again = input("\nDo you want to play again? (Yes/No): ").strip().upper()

    except ValueError:
        print("\nInvalid input ❌")
        print("The quiz has ended because an invalid value was entered.")
        break

print("Thanks for playing! 👋")



