"""
CodSoft AI Internship - Task 2: Tic-Tac-Toe AI
A command-line Tic-Tac-Toe game where a human plays against an AI
that uses the Minimax algorithm.
"""

HUMAN = "X"
AI = "O"
EMPTY = " "


def print_board(board):
    """Display the Tic-Tac-Toe board."""
    print()
    for row in range(3):
        print(" " + " | ".join(board[row * 3:(row + 1) * 3]))
        if row < 2:
            print("---+---+---")
    print()


def get_winner(board):
    """Return X or O if there is a winner, otherwise None."""
    winning_lines = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6)
    ]

    for a, b, c in winning_lines:
        if board[a] != EMPTY and board[a] == board[b] == board[c]:
            return board[a]
    return None


def is_draw(board):
    """Return True when the board is full and nobody has won."""
    return EMPTY not in board and get_winner(board) is None


def minimax(board, depth, is_maximizing):
    """
    Minimax algorithm:
    AI tries to maximize the score; human tries to minimize it.
    Depth makes the AI prefer quicker wins and slower losses.
    """
    winner = get_winner(board)

    if winner == AI:
        return 10 - depth
    if winner == HUMAN:
        return depth - 10
    if is_draw(board):
        return 0

    if is_maximizing:
        best_score = float("-inf")
        for index in range(9):
            if board[index] == EMPTY:
                board[index] = AI
                score = minimax(board, depth + 1, False)
                board[index] = EMPTY
                best_score = max(best_score, score)
        return best_score

    best_score = float("inf")
    for index in range(9):
        if board[index] == EMPTY:
            board[index] = HUMAN
            score = minimax(board, depth + 1, True)
            board[index] = EMPTY
            best_score = min(best_score, score)
    return best_score


def find_best_move(board):
    """Find the best available move for the AI."""
    best_score = float("-inf")
    best_move = None

    for index in range(9):
        if board[index] == EMPTY:
            board[index] = AI
            score = minimax(board, 0, False)
            board[index] = EMPTY

            if score > best_score:
                best_score = score
                best_move = index

    return best_move


def get_human_move(board):
    """Ask the player for a valid position from 1 to 9."""
    while True:
        choice = input("Choose a position (1-9): ").strip()

        if not choice.isdigit() or not 1 <= int(choice) <= 9:
            print("Please enter a number from 1 to 9.")
            continue

        index = int(choice) - 1
        if board[index] != EMPTY:
            print("That position is already occupied. Choose another.")
            continue

        return index


def play_game():
    """Run one complete game."""
    board = [str(number) for number in range(1, 10)]
    # Empty positions are represented by their position numbers initially.
    # Convert them to EMPTY for game logic while retaining position labels
    # in the displayed board.
    board = [EMPTY] * 9

    print("=" * 39)
    print("          TIC-TAC-TOE AI")
    print("=" * 39)
    print("You are X. The AI is O.")
    print("Choose a position using the number layout below:")
    print(" 1 | 2 | 3\n---+---+---\n 4 | 5 | 6\n---+---+---\n 7 | 8 | 9")

    while True:
        print_board([
            board[i] if board[i] != EMPTY else str(i + 1)
            for i in range(9)
        ])

        print("Your turn (X).")
        human_move = get_human_move(board)
        board[human_move] = HUMAN

        if get_winner(board) == HUMAN:
            print_board(board)
            print("Congratulations! You win!")
            break
        if is_draw(board):
            print_board(board)
            print("It's a draw!")
            break

        ai_move = find_best_move(board)
        if ai_move is not None:
            board[ai_move] = AI
            print(f"AI chooses position {ai_move + 1}.")

        if get_winner(board) == AI:
            print_board(board)
            print("AI wins! Better luck next time.")
            break
        if is_draw(board):
            print_board(board)
            print("It's a draw!")
            break

    print("\nGame over. Thanks for playing!")


if __name__ == "__main__":
    play_game()
