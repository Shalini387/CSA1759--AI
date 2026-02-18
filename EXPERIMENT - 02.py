N = 8
board = [-1] * N

def is_safe(r, c):
    for i in range(r):
        if board[i] == c or abs(board[i] - c) == r - i:
            return False
    return True

def solve(r):
    if r == N:
        for i in range(N):
            for j in range(N):
                print("Q" if board[i] == j else ".", end=" ")
            print()
        return True
    for c in range(N):
        if is_safe(r, c):
            board[r] = c
            if solve(r + 1):
                return True
            board[r] = -1
    return False

solve(0)
