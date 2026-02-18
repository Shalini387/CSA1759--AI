states = ['A', 'B', 'C', 'D']
colors = ['Red', 'Green', 'Blue']

neighbors = {
    'A': ['B', 'C'],
    'B': ['A', 'C', 'D'],
    'C': ['A', 'B', 'D'],
    'D': ['B', 'C']
}

assignment = {}

def is_valid(state, color):
    for n in neighbors[state]:
        if n in assignment and assignment[n] == color:
            return False
    return True

def map_coloring():
    if len(assignment) == len(states):
        return True
    state = states[len(assignment)]
    for color in colors:
        if is_valid(state, color):
            assignment[state] = color
            if map_coloring():
                return True
            assignment.pop(state)
    return False

map_coloring()
print(assignment)
