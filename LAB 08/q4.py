words = ["CAT", "BAD", "GOOD", "HAT", "KEYS"]

dictionary = ["CAT", "BAD", "GOOD", "HAT", "KEYS"]

PENALTY = -2


def validate_word(word, available):

    if word not in dictionary:
        return False

    if word not in available:
        return False

    return True


def calculate_score(word):

    if word in dictionary:
        return len(word)

    return PENALTY


def minimax(available, maximizing, alpha, beta):

    if not available:
        return 0

    if maximizing:

        best = float("-inf")

        for word in available:

            remaining = [w for w in available if w != word]

            score = calculate_score(word) + minimax(
                remaining, False, alpha, beta
            )

            best = max(best, score)
            alpha = max(alpha, best)

            if beta <= alpha:
                break

        return best

    else:

        best = float("inf")

        for word in available:

            remaining = [w for w in available if w != word]

            score = -calculate_score(word) + minimax(
                remaining, True, alpha, beta
            )

            best = min(best, score)
            beta = min(beta, best)

            if beta <= alpha:
                break

        return best


def best_move(available, maximizing):

    best_score = float("-inf") if maximizing else float("inf")
    selected_word = None

    for word in available:

        remaining = [w for w in available if w != word]

        if maximizing:
            score = calculate_score(word) + minimax(
                remaining, False,
                float("-inf"), float("inf")
            )

            if score > best_score:
                best_score = score
                selected_word = word

        else:
            score = -calculate_score(word) + minimax(
                remaining, True,
                float("-inf"), float("inf")
            )

            if score < best_score:
                best_score = score
                selected_word = word

    return selected_word


def play():

    available = words.copy()

    max_score = 0
    min_score = 0

    maximizing = True

    print("Available Words:", available)

    while available:

        word = best_move(available, maximizing)

        if not validate_word(word, available):
            print("Invalid Word! Penalty:", PENALTY)

            if maximizing:
                max_score += PENALTY
            else:
                min_score += PENALTY

        else:

            points = calculate_score(word)

            if maximizing:
                max_score += points
                print("Max selects:", word, "Points:", points)

            else:
                min_score += points
                print("Min selects:", word, "Points:", points)

        available.remove(word)

        print("Remaining Words:", available)

        maximizing = not maximizing

    print("\nFinal Scores:")
    print("Max:", max_score)
    print("Min:", min_score)

    if max_score > min_score:
        print("Winner: Max")

    elif min_score > max_score:
        print("Winner: Min")

    else:
        print("Game Draw!")


play()
