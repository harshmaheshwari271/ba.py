import requests
import random
import html

print("🎯 Welcome to the Trivia Quiz Game!")
print("Fetching trivia questions... Please wait.\n")

url = "https://opentdb.com/api.php?amount=5&type=multiple"
response = requests.get(url)
data = response.json()

score = 0

for i, item in enumerate(data["results"], start=1):
    question = html.unescape(item["question"])
    correct = html.unescape(item["correct_answer"])
    options = [html.unescape(opt) for opt in item["incorrect_answers"]]
    options.append(correct)
    random.shuffle(options)

    print(f"\nQuestion {i}: {question}")
    for j, option in enumerate(options, start=1):
        print(f"{j}. {option}")

    try:
        answer = int(input("Your answer (1-4): "))
        if options[answer - 1] == correct:
            print("✅ Correct!")
            score += 1
        else:
            print(f"❌ Wrong! The correct answer was: {correct}")
    except:
        print("Invalid input! Skipping question.")

print(f"\n🏁 Quiz Over! Your final score: {score}/5")
