#TriviaQuiz

import random

def trivia_quiz():
    print("\n=== TRIVIA QUIZ ===")
    print("Welcome to Trivia Quiz!")
    print("How it works:")
    print("- You will be asked 5 random multiple-choice questions.")
    print("- Type A, B, C, or D to answer.")
    print("Correct = +10 points | Wrong = 0 points\n")

    questions = [
        {
            "question": "Which planet is known as the Red Planet?",
            "options": ["A) Earth", "B) Mars", "C) Jupiter", "D) Venus"],
            "answer": "B"
        },
        {
            "question": "Who wrote 'Harry Potter'?",
            "options": ["A) J.K. Rowling", "B) Enid Blyton", "C) Rick Riordan", "D) Roald Dahl"],
            "answer": "A"
        },
        {
            "question": "What is the capital of France?",
            "options": ["A) Rome", "B) Berlin", "C) Paris", "D) Madrid"],
            "answer": "C"
        },
        {
            "question": "Which gas do plants release during photosynthesis?",
            "options": ["A) Oxygen", "B) Carbon Dioxide", "C) Hydrogen", "D) Nitrogen"],
            "answer": "A"
        },
        {
            "question": "Which is the largest mammal?",
            "options": ["A) Elephant", "B) Blue Whale", "C) Giraffe", "D) Orca"],
            "answer": "B"
        },
        {
            "question": "Which programming language is known as the 'snake'?",
            "options": ["A) Java", "B) Python", "C) C++", "D) Ruby"],
            "answer": "B"
        }
    ]

    score = 0
    chosen = random.sample(questions, 5)  # pick 5 random questions

    for i, q in enumerate(chosen, 1):
        print(f"Q{i}: {q['question']}")
        for option in q["options"]:
            print(option)
        answer = input("Your answer (A/B/C/D): ").upper()

        if answer == q["answer"]:
            print("✅ Correct! +10 points\n")
            score += 10
        else:
            print(f"❌ Wrong! The correct answer was {q['answer']}\n")

    print(f"🏆 Your total score in Trivia Quiz: {score} / 50")
    return score
    print("***********************")
    Arcade()
if __name__ == "__main__":
    trivia_quiz()
