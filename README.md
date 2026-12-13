# Task 1 - Rule-Based Chatbot

## About the Project
This is a beginner-friendly, rule-based chatbot developed using Python. It takes messages from the user and responds using predefined keyword rules.

## Features
- Responds to greetings such as `hello`, `hi`, and `hey`
- Answers simple questions such as `how are you`
- Introduces itself when asked its name
- Provides a basic help message
- Responds to thank-you messages
- Ends the conversation when the user types `bye`, `exit`, or `quit`

## Technology Used
- Python 3
- Python built-in functions and conditional statements
- No external libraries are required

## Project Structure
```text
Task1_Chatbot/
├── chatbot.py
└── README.md
```

## How to Run

### 1. Install Python
Install Python 3 if it is not already installed. During installation on Windows, select **Add Python to PATH**.

### 2. Open the Project
Open the `Task1_Chatbot` folder in Visual Studio Code.

### 3. Open the Terminal
In VS Code, select **Terminal → New Terminal**.

### 4. Run the Program
On Windows, enter:

```bash
py chatbot.py
```

On macOS or Linux, enter:

```bash
python3 chatbot.py
```

## Sample Output

```text
=============================================
       WELCOME TO PRANITI'S CHATBOT
=============================================
Chatbot is ready! Start chatting.
Type 'bye', 'exit', or 'quit' to end the chat.

You: hello
Bot: Hello! Welcome to Praniti's Chatbot. How can I help you?

You: how are you
Bot: I'm doing great! Thank you for asking. How are you?

You: bye
Bot: Goodbye! Have a wonderful day.
```

## How It Works
1. The program accepts a message from the user.
2. It converts the message to lowercase so that keyword matching is not case-sensitive.
3. It checks the message against predefined conditions.
4. It displays the matching response.
5. It repeats until the user enters `bye`, `exit`, or `quit`.

## Limitations
- This is a rule-based chatbot, not an AI language model.
- It can only respond to the keywords and phrases defined in the program.
- It does not learn from conversations.

## Author
Praniti Choudhary
