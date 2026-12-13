board = [[" " for _ in range(3)] for _ in range(3)]

def display():
    for row in board:
        print("|".join(row))
        print("-" * 5)

def winner():
    for i in range(3):
        if board[i][0] == board[i][1] == board[i][2] != " ":
            return board[i][0]

        if board[0][i] == board[1][i] == board[2][i] != " ":
            return board[0][i]

    if board[0][0] == board[1][1] == board[2][2] != " ":
        return board[0][0]

    if board[0][2] == board[1][1] == board[2][0] != " ":
        return board[0][2]

    return None

def minimax(is_max):
    result = winner()

    if result == "X":
        return 1
    if result == "O":
        return -1
    if all(board[i][j] != " " for i in range(3) for j in range(3)):
        return 0

    if is_max:
        best = -100

        for i in range(3):
            for j in range(3):
                if board[i][j] == " ":
                    board[i][j] = "X"
                    score = minimax(False)
                    board[i][j] = " "
                    best = max(best, score)

        return best

    else:
        best = 100

        for i in range(3):
            for j in range(3):
                if board[i][j] == " ":
                    board[i][j] = "O"
                    score = minimax(True)
                    board[i][j] = " "
                    best = min(best, score)

        return best

def ai_move():
    best_score = -100
    move = None

    for i in range(3):
        for j in range(3):
            if board[i][j] == " ":
                board[i][j] = "X"
                score = minimax(False)
                board[i][j] = " "

                if score > best_score:
                    best_score = score
                    move = (i, j)

    if move:
        board[move[0]][move[1]] = "X"

def play():
    print("TIC TAC TOE")
    display()

    while True:
        try:
            r, c = map(int, input("Enter row and column (0-2): ").split())

            if r not in range(3) or c not in range(3):
                print("Invalid position!")
                continue

            if board[r][c] != " ":
                print("Cell already occupied!")
                continue

            board[r][c] = "O"
            display()

            if winner() == "O":
                print("Human Wins!")
                break

            if all(board[i][j] != " " for i in range(3) for j in range(3)):
                print("Game Draw!")
                break

            print("AI Turn:")
            ai_move()
            display()

            if winner() == "X":
                print("AI Wins!")
                break

            if all(board[i][j] != " " for i in range(3) for j in range(3)):
                print("Game Draw!")
                break

        except ValueError:
            print("Enter two numbers separated by space!")

play()
