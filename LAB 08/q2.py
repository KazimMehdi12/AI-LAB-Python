coins = [3, 9, 1, 2, 7, 5]

def minimax(left, right, maximizing, alpha, beta):

    if left > right:
        return 0

    if maximizing:
        left_score = coins[left] + minimax(
            left + 1, right, False, alpha, beta
        )

        right_score = coins[right] + minimax(
            left, right - 1, False, alpha, beta
        )

        return max(left_score, right_score)

    else:
        left_score = -coins[left] + minimax(
            left + 1, right, True, alpha, beta
        )

        right_score = -coins[right] + minimax(
            left, right - 1, True, alpha, beta
        )

        return min(left_score, right_score)

def find_best_move(coins):

    alpha = float("-inf")
    beta = float("inf")

    left_score = coins[0] - minimax(
        1, len(coins) - 1, False, alpha, beta
    )

    right_score = coins[-1] - minimax(
        0, len(coins) - 2, False, alpha, beta
    )

    if left_score >= right_score:
        return 0
    return len(coins) - 1

def play():

    remaining = coins.copy()
    max_score = 0
    min_score = 0
    maximizing = True

    print("Initial Coins:", remaining)

    while remaining:

        if maximizing:
            index = find_best_move(remaining)
            coin = remaining.pop(index)
            max_score += coin
            print("Max picks", coin)

        else:
            left = remaining[0]
            right = remaining[-1]

            if left >= right:
                coin = remaining.pop(0)
            else:
                coin = remaining.pop()

            min_score += coin
            print("Min picks", coin)

        print("Remaining Coins:", remaining)
        maximizing = not maximizing

    print("\nFinal Scores")
    print("Max:", max_score)
    print("Min:", min_score)

    if max_score > min_score:
        print("Winner: Max")
    elif min_score > max_score:
        print("Winner: Min")
    else:
        print("Game Draw!")

play()
