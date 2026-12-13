import chess

def evaluate_board(board):
    if board.is_checkmate():
        return -10000 if board.turn else 10000

    if board.is_stalemate():
        return 0

    values = {
        chess.PAWN: 1,
        chess.KNIGHT: 3,
        chess.BISHOP: 3,
        chess.ROOK: 5,
        chess.QUEEN: 9,
        chess.KING: 0
    }

    score = 0

    for piece_type, value in values.items():
        score += len(board.pieces(piece_type, chess.WHITE)) * value
        score -= len(board.pieces(piece_type, chess.BLACK)) * value

    return score if board.turn == chess.WHITE else -score


def beam_search(board, beam_width, depth):

    beam = [(board.copy(), [])]

    for level in range(depth):
        candidates = []

        for current_board, path in beam:

            if current_board.is_game_over():
                candidates.append((current_board, path))
                continue

            for move in current_board.legal_moves:

                new_board = current_board.copy()
                new_board.push(move)

                score = evaluate_board(new_board)

                candidates.append(
                    (new_board, path + [move.uci()])
                )

        candidates.sort(
            key=lambda x: evaluate_board(x[0]),
            reverse=True
        )

        beam = candidates[:beam_width]

        if not beam:
            break

    best_board, best_path = max(
        beam,
        key=lambda x: evaluate_board(x[0])
    )

    print("Best Move Sequence:", best_path)
    print("Final Evaluation Score:", evaluate_board(best_board))


board = chess.Board()

beam_search(board, beam_width=3, depth=3)