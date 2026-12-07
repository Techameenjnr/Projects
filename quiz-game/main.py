QUESTIONS = [
    {
        "question": "Which Python data type stores a sequence of items?",
        "options": ["A. int", "B. list", "C. bool", "D. float"],
        "answer": "B",
    },
    {
        "question": "Which keyword is used to define a function in Python?",
        "options": ["A. func", "B. function", "C. def", "D. make"],
        "answer": "C",
    },
    {
        "question": "Which loop is useful when you want to repeat while a condition is true?",
        "options": ["A. while", "B. switch", "C. class", "D. import"],
        "answer": "A",
    },
    {
        "question": "Which symbol is used for comments on a single line in Python?",
        "options": ["A. //", "B. <!--", "C. **", "D. #"],
        "answer": "D",
    },
    {
        "question": "Which built-in function displays output in the terminal?",
        "options": ["A. input()", "B. print()", "C. len()", "D. type()"],
        "answer": "B",
    },
]


def run_quiz(questions):
    score = 0

    for number, item in enumerate(questions, start=1):
        print(f"\nQuestion {number}: {item['question']}")
        for option in item["options"]:
            print(option)

        answer = input("Your answer (A-D): ").strip().upper()
        if answer == item["answer"]:
            print("Correct!")
            score += 1
        else:
            print(f"Not quite. The correct answer is {item['answer']}.")

    return score


def main():
    print("=== Python Fundamentals Quiz ===")
    print(f"You have {len(QUESTIONS)} questions.")

    score = run_quiz(QUESTIONS)
    percentage = (score / len(QUESTIONS)) * 100

    print("\n--- Quiz Result ---")
    print(f"Score: {score}/{len(QUESTIONS)}")
    print(f"Percentage: {percentage:.0f}%")

    if score == len(QUESTIONS):
        print("Excellent work!")
    elif score >= len(QUESTIONS) // 2:
        print("Good effort. Keep practising!")
    else:
        print("Keep learning and try again!")


if __name__ == "__main__":
    main()
