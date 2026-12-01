import math

HUMAN = "X"
AI = "O"
EMPTY = " "

WIN_LINES = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),   # rows
    (0, 3, 6), (1, 4, 7), (2, 5, 8),   # columns
    (0, 4, 8), (2, 4, 6),              # diagonals
]


def print_board(board):
    print()
    for r in range(3):
        row = board[r * 3:(r + 1) * 3]
        print(" " + " | ".join(row))
        if r < 2:
            print("---+---+---")
    print()


def print_help():
    print("Board positions:")
    print(" 1 | 2 | 3\n---+---+---\n 4 | 5 | 6\n---+---+---\n 7 | 8 | 9")


def winner(board):
    """Return 'X', 'O' or None."""
    for a, b, c in WIN_LINES:
        if board[a] != EMPTY and board[a] == board[b] == board[c]:
            return board[a]
    return None


def is_full(board):
    return EMPTY not in board


def available_moves(board):
    return [i for i, cell in enumerate(board) if cell == EMPTY]


def minimax(board, depth, alpha, beta, maximizing):
    """
    Minimax with alpha-beta pruning.
    Score: +10 - depth if AI wins, depth - 10 if human wins, 0 for draw.
    (Depth makes the AI prefer faster wins and slower losses.)
    """
    w = winner(board)
    if w == AI:
        return 10 - depth
    if w == HUMAN:
        return depth - 10
    if is_full(board):
        return 0

    if maximizing:                      
        best = -math.inf
        for m in available_moves(board):
            board[m] = AI
            best = max(best, minimax(board, depth + 1, alpha, beta, False))
            board[m] = EMPTY
            alpha = max(alpha, best)
            if beta <= alpha:            
                break
        return best
    else:                                
        best = math.inf
        for m in available_moves(board):
            board[m] = HUMAN
            best = min(best, minimax(board, depth + 1, alpha, beta, True))
            board[m] = EMPTY
            beta = min(beta, best)
            if beta <= alpha:            
                break
        return best


def best_move(board):
    """Return the best index (0-8) for the AI."""
    best_score = -math.inf
    move = None
    for m in available_moves(board):
        board[m] = AI
        score = minimax(board, 1, -math.inf, math.inf, False)
        board[m] = EMPTY
        if score > best_score:
            best_score, move = score, m
    return move


def human_turn(board):
    while True:
        try:
            pos = int(input("Your move (1-9): ")) - 1
            if pos in available_moves(board):
                board[pos] = HUMAN
                return
            print("That square is taken or invalid. Try again.")
        except ValueError:
            print("Please enter a number from 1 to 9.")


def play():
    board = [EMPTY] * 9
    print("=== Tic-Tac-Toe AI ===  You: X   AI: O")
    print_help()

    while True:
        first = input("Do you want to go first? (y/n): ").strip().lower()
        if first.startswith(("y", "n")):
            break
        print("Please answer y or n.")
    human_turn_now = first.startswith("y")

    while True:
        print_board(board)
        if human_turn_now:
            human_turn(board)
        else:
            print("AI is thinking...")
            board[best_move(board)] = AI

        w = winner(board)
        if w or is_full(board):
            print_board(board)
            if w == HUMAN:
                print("You win!")       
            elif w == AI:
                print("AI wins!")
            else:
                print("It's a draw!")
            break
        human_turn_now = not human_turn_now


if __name__ == "__main__":
    while True:
        play()
        if input("Play again? (y/n): ").strip().lower() != "y":
            print("Thanks for playing!")
            break