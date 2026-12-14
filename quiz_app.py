def welcome(name):
    print(f"Hello, {name}! Welcome to the Quiz.")
    print("Let's test your knowledge!")


def display_question(q):
    print(q["question"])

    for option in q["options"]:
        print(option)


def check_answer(q, answer):
    if answer == q["answer"]:
        print("Correct!")
        return True
    else:
        print("Incorrect!")
        print(f"The correct answer is {q['answer']}")
        return False


def show_result(name, score, correct_answers, incorrect_answers):

    if score == len(questions):
        print(f"Congratulations, {name}! You answered all questions correctly!")
    else:
        print(f"{name}, your final score is {score}/{len(questions)}")
        print(f"Correct answers: {correct_answers}")
        print(f"Incorrect answers: {incorrect_answers}")
        print("Better luck next time!")


print("===== WELCOME TO PYTHON QUIZ =====")



questions = [
    {
        "question": "What is 10 + 15?",
        "options": ["A. 20", "B. 25", "C. 30", "D. 35"],
        "answer": "B"
    },
    {
        "question": "What is 20% of 100?",
        "options": ["A. 10", "B. 15", "C. 20", "D. 25"],
        "answer": "C"
    },
    {
        "question": "Find the next number: 2, 4, 6, 8, ?",
        "options": ["A. 9", "B. 10", "C. 11", "D. 12"],
        "answer": "B"
    },
    {
        "question": "A pen costs ₹10. What is the cost of 5 pens?",
        "options": ["A. ₹40", "B. ₹45", "C. ₹50", "D. ₹60"],
        "answer": "C"
    },
    {
        "question": "What is the average of 10, 20 and 30?",
        "options": ["A. 15", "B. 20", "C. 25", "D. 30"],
        "answer": "B"
    },
    {
        "question": "If 1 dozen apples contains 12 apples, how many apples are in 3 dozen?",
        "options": ["A. 24", "B. 30", "C. 36", "D. 40"],
        "answer": "C"
    },
    {
        "question": "A person travels 60 km in 2 hours. What is the average speed?",
        "options": ["A. 20 km/h", "B. 30 km/h", "C. 40 km/h", "D. 60 km/h"],
        "answer": "B"
    },
    {
        "question": "Which number is the odd one out?",
        "options": ["A. 4", "B. 9", "C. 16", "D. 20"],
        "answer": "D"
    },
    {
        "question": "If today is Monday, what day will it be after 3 days?",
        "options": ["A. Wednesday", "B. Thursday", "C. Friday", "D. Saturday"],
        "answer": "B"
    },
    {
        "question": "A shirt costs ₹500. If you get a discount of ₹100, what is the final price?",
        "options": ["A. ₹300", "B. ₹350", "C. ₹400", "D. ₹450"],
        "answer": "C"
    }
]


play_again = "yes"

while play_again == "yes":

    try:
        name = input("Enter your name: ")
        welcome(name)

        score = 0
        correct_answers = 0
        incorrect_answers = 0

        for q in questions:

            display_question(q)

            answer = input("Enter your answer (A/B/C/D): ").upper()

            while answer not in ["A", "B", "C", "D"]:
                print("Invalid answer. Please enter A, B, C, or D.")
                answer = input("Enter your answer (A/B/C/D): ").upper()

            result = check_answer(q, answer)

            if result:
                score += 1
                correct_answers += 1
            else:
                incorrect_answers += 1

        show_result(name, score, correct_answers, incorrect_answers)

        play_again = input("Do you want to play again? (yes/no): ").lower()

        while play_again not in ["yes", "no"]:
            print("Please enter yes or no.")
            play_again = input("Do you want to play again? (yes/no): ").lower()

    except (EOFError, KeyboardInterrupt):
        break

print("Thank you for playing!")