import math

def alphabeta(n, depth, alpha, beta, is_max):
    # Terminal condition
    if n == 0:
        return -1 if is_max else 1

    if is_max:
        best = -math.inf
        for move in [1, 2]:
            if n - move >= 0:
                value = alphabeta(n - move, depth + 1, alpha, beta, False)
                best = max(best, value)
                alpha = max(alpha, best)

                if beta <= alpha:
                    break   # Beta cut-off
        return best
    else:
        best = math.inf
        for move in [1, 2]:
            if n - move >= 0:
                value = alphabeta(n - move, depth + 1, alpha, beta, True)
                best = min(best, value)
                beta = min(beta, best)

                if beta <= alpha:
                    break   # Alpha cut-off
        return best

def best_move(n):
    best_score = -math.inf
    move = 1
    for m in [1, 2]:
        if n - m >= 0:
            score = alphabeta(n - m, 0, -math.inf, math.inf, False)
            if score > best_score:
                best_score = score
                move = m
    return move

# Game loop
n = 7  # starting number

while n > 0:
    print("\nNumber:", n)
    user = int(input("Your move (1 or 2): "))
    n -= user

    if n <= 0:
        print("🎉 You win!")
        break

    ai = best_move(n)
    print("AI chooses:", ai)
    n -= ai

    if n <= 0:
        print("🤖 AI wins!")
        break
