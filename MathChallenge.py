#MathChallenge

import random

def math_challenge():
    print("\n=== MATH CHALLENGE ===")
    print("Welcome to Math Challenge!")
    print("How it works:")
    print("- You will be asked 5 random math questions.")
    print("- Questions can be Addition (+), Subtraction (-), Multiplication (×), or Division (÷).")
    print("- Answer correctly to earn points.")
    print("Correct = +10 points | Wrong = 0 points")
    print("Max Score = 50 points\n")

    score = 0
    operations = ["+", "-", "*", "/"]

    for i in range(1, 6):  # 5 questions
        num1 = random.randint(1, 20)
        num2 = random.randint(1, 20)
        op = random.choice(operations)

        # avoid messy divisions
        if op == "/":
            num1 = num1 * num2  

        question = f"{num1} {op} {num2}"
        correct_answer = round(eval(question))  

        print(f"Q{i}: {question} = ?")
        try:
            answer = int(input("Your answer: "))
            if answer == correct_answer:
                print("✅ Correct! +10 points\n")
                score += 10
            else:
                print(f"❌ Wrong! The correct answer was {correct_answer}\n")
        except ValueError:
            print(f"⚠️ Invalid input! The correct answer was {correct_answer}\n")

    print(f"🏆 Your total score in Math Challenge: {score} / 50")
    return score
    print("***********************")
    Arcade()
if __name__ == "__main__":
    math_challenge()
