"""
Task 1: Rule-Based Chatbot
A simple command-line chatbot built using Python.
"""

def get_response(user_message):
    """Return a response based on keywords in the user's message."""
    message = user_message.lower().strip()

    if any(word in message for word in ["hello", "hi", "hey"]):
        return "Hello! Welcome to Praniti's Chatbot. How can I help you?"
    elif "how are you" in message:
        return "I'm doing great! Thank you for asking. How are you?"
    elif any(word in message for word in ["your name", "who are you"]):
        return "I am Praniti's Chatbot, a simple Python rule-based chatbot."
    elif "help" in message:
        return "I can respond to greetings, questions about my name, and a few common messages."
    elif any(word in message for word in ["thank you", "thanks"]):
        return "You're welcome! Happy to help."
    elif any(word in message for word in ["bye", "exit", "quit"]):
        return "Goodbye! Have a wonderful day."
    else:
        return "Sorry, I don't understand that yet. Try saying 'hello', 'how are you', or 'help'."


def main():
    print("=" * 45)
    print("       WELCOME TO PRANITI'S CHATBOT")
    print("=" * 45)
    print("Chatbot is ready! Start chatting.")
    print("Type 'bye', 'exit', or 'quit' to end the chat.\n")

    while True:
        user_message = input("You: ").strip()

        if not user_message:
            print("Bot: Please type something so I can respond.\n")
            continue

        response = get_response(user_message)
        print(f"Bot: {response}\n")

        if user_message.lower().strip() in ["bye", "exit", "quit"]:
            break


if __name__ == "__main__":
    main()
