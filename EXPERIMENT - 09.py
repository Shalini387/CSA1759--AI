from itertools import permutations

cities = ['A', 'B', 'C', 'D']
dist = {
    ('A','B'):10, ('B','A'):10,
    ('A','C'):15, ('C','A'):15,
    ('A','D'):20, ('D','A'):20,
    ('B','C'):35, ('C','B'):35,
    ('B','D'):25, ('D','B'):25,
    ('C','D'):30, ('D','C'):30
}

min_cost = float('inf')

for path in permutations(cities):
    cost = 0
    for i in range(len(path)-1):
        cost += dist[(path[i], path[i+1])]
    cost += dist[(path[-1], path[0])]
    min_cost = min(min_cost, cost)

print("Minimum cost:", min_cost)
