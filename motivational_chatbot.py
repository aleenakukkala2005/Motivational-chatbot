import random

def chatbot():
    print("Hello! I am your Motivational Bot. Type 'quote' to get inspired or 'exit' to leave.")

    quotes = [
        "Believe in yourself!",
        "You can do it!",
        "Never give up!",
        "Dream big, work hard!",
        "Stay positive and strong!"
    ]

    while True:
        user_input = input("You: ").lower()

        if user_input == "quote":
            print("Bot:", random.choice(quotes))
        elif user_input == "exit":
            print("Bot: Goodbye! Stay motivated!")
            break
        else:
            print("Bot: Type 'quote' to get a motivational quote or 'exit' to quit.")

chatbot()