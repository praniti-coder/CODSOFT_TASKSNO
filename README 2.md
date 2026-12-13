# Task 2 - Tic-Tac-Toe AI

## About the Project
This project is a command-line Tic-Tac-Toe game developed in Python for the CodSoft AI Internship. A human player (`X`) plays against the computer (`O`). The computer uses the **Minimax algorithm** to choose its moves.

## Features
- Human vs. AI gameplay
- 3 × 3 Tic-Tac-Toe board
- Minimax algorithm for AI decision-making
- Input validation for invalid or occupied positions
- Detects wins, losses, and draws
- Prefers quicker wins and delays unavoidable losses using search depth

## Technology Used
- Python 3
- Minimax algorithm
- Python built-in functions (no external libraries required)

## Project Structure
```text
Task2_Tic_Tac_Toe_AI/
├── tic_tac_toe_ai.py
└── README.md
```

## How to Run

### 1. Install Python
Install Python 3 if it is not already installed. On Windows, select **Add Python to PATH** during installation.

### 2. Open the Project
Open the `Task2_Tic_Tac_Toe_AI` folder in Visual Studio Code.

### 3. Open the Terminal
In VS Code, select **Terminal → New Terminal**.

### 4. Run the Game
On Windows:
```bash
py tic_tac_toe_ai.py
```

On macOS or Linux:
```bash
python3 tic_tac_toe_ai.py
```

## How to Play
- You play as `X`; the computer plays as `O`.
- Select a position by entering a number from 1 to 9.
- The positions are arranged as follows:

```text
 1 | 2 | 3
---+---+---
 4 | 5 | 6
---+---+---
 7 | 8 | 9
```

- The first player to place three marks in a horizontal, vertical, or diagonal line wins.
- If all nine positions are filled and nobody wins, the game is a draw.

## How the Minimax Algorithm Works
1. The AI checks each available position.
2. It simulates possible future moves for both players.
3. It assigns scores to outcomes: AI win, human win, or draw.
4. The AI selects the move with the highest score.
5. The search depth helps it prefer faster wins and postpone losses.

## Limitations
- The game runs in the terminal; it does not include a graphical interface.
- The AI assumes the human player also makes valid moves.
- The program is designed for a single local player and does not save match history.

## Author
Praniti Choudhary
