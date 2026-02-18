from collections import deque

def is_valid(m, c):
    return (m == 0 or m >= c) and 0 <= m <= 3 and 0 <= c <= 3

def missionaries_cannibals():
    start = (3, 3, 0)
    goal = (0, 0, 1)
    q = deque([(start, [])])
    visited = set()

    while q:
        (m, c, b), path = q.popleft()
        if (m, c, b) in visited:
            continue
        visited.add((m, c, b))
        path = path + [(m, c, b)]

        if (m, c, b) == goal:
            for state in path:
                print(state)
            return

        moves = [(1,0),(2,0),(0,1),(0,2),(1,1)]
        for dm, dc in moves:
            if b == 0:
                nm, nc, nb = m-dm, c-dc, 1
            else:
                nm, nc, nb = m+dm, c+dc, 0

            if is_valid(nm, nc) and is_valid(3-nm, 3-nc):
                q.append(((nm, nc, nb), path))

missionaries_cannibals()
