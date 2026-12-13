import chess

AI = chess.BLACK
DEPTH = 3

piece_values = {
    chess.PAWN: 100,
    chess.KNIGHT: 320,
    chess.BISHOP: 330,
    chess.ROOK: 500,
    chess.QUEEN: 900,
    chess.KING: 20000
}


def evaluate(board):

    if board.is_checkmate():
        if board.turn == AI:
            return -100000
        return 100000

    if board.is_game_over(claim_draw=True):
        return 0

    score = 0

    for square, piece in board.piece_map().items():

        value = piece_values[piece.piece_type]

        if piece.color == AI:
            score += value
        else:
            score -= value

        file = chess.square_file(square)
        rank = chess.square_rank(square)

        center_bonus = 3 - (
            abs(3.5 - file) + abs(3.5 - rank)
        )

        if piece.color == AI:
            score += center_bonus * 5
        else:
            score -= center_bonus * 5

    return score


def minimax(board, depth, alpha, beta, maximizing):

    if depth == 0 or board.is_game_over(claim_draw=True):
        return evaluate(board)

    moves = list(board.legal_moves)

    if maximizing:

        best = float("-inf")

        for move in moves:
            board.push(move)

            score = minimax(
                board, depth - 1, alpha, beta, False
            )

            board.pop()

            best = max(best, score)
            alpha = max(alpha, best)

            if beta <= alpha:
                break

        return best

    else:

        best = float("inf")

        for move in moves:
            board.push(move)

            score = minimax(
                board, depth - 1, alpha, beta, True
            )

            board.pop()

            best = min(best, score)
            beta = min(beta, best)

            if beta <= alpha:
                break

        return best


def ai_move(board):

    best_score = float("-inf")
    best_move = None

    for move in board.legal_moves:

        board.push(move)

        score = minimax(
            board,
            DEPTH - 1,
            float("-inf"),
            float("inf"),
            False
        )

        board.pop()

        if score > best_score:
            best_score = score
            best_move = move

    return best_move


def play():

    board = chess.Board()

    print("Chess AI Game")
    print("You are White. AI is Black.")
    print("Enter moves in UCI format, e.g. e2e4")

    while not board.is_game_over(claim_draw=True):

        print("\n", board)

        if board.turn == chess.WHITE:

            move_text = input("Your move: ").strip()

            try:
                move = chess.Move.from_uci(move_text)

                if move not in board.legal_moves:
                    print("Invalid move!")
                    continue

                board.push(move)

            except ValueError:
                print("Enter a valid move like e2e4")
                continue

        else:

            print("AI is thinking...")

            move = ai_move(board)

            if move is None:
                break

            print("AI Move:", move.uci())
            board.push(move)

    print("\nFinal Board:")
    print(board)

    print("\nGame Over!")
    print("Result:", board.result(claim_draw=True))
    print("Reason:", board.outcome(claim_draw=True).termination)


play()
