
import heapq

goal = (1, 2, 3,
        4, 5, 6,
        7, 8, 0)

def heuristic(state):
    distance = 0
    for i in range(9):
        if state[i] != 0:
            target = state[i] - 1
            distance += abs(i // 3 - target // 3)
            distance += abs(i % 3 - target % 3)
    return distance

def solve(start):
    pq = []
    heapq.heappush(pq, (heuristic(start), 0, start))
    visited = set()
    parent = {start: None}

    while pq:
        f, g, state = heapq.heappop(pq)

        if state == goal:
            path = []
            while state:
                path.append(state)
                state = parent[state]
            return path[::-1]

        if state in visited:
            continue

        visited.add(state)
        zero = state.index(0)

        for move in [-3, 3, -1, 1]:
            new_pos = zero + move

            if new_pos < 0 or new_pos >= 9:
                continue

            if move == -1 and zero % 3 == 0:
                continue
            if move == 1 and zero % 3 == 2:
                continue

            new_state = list(state)
            new_state[zero], new_state[new_pos] = \
                new_state[new_pos], new_state[zero]
            new_state = tuple(new_state)

            if new_state not in visited:
                parent[new_state] = state
                heapq.heappush(
                    pq,
                    (g + 1 + heuristic(new_state),
                     g + 1, new_state)
                )

    return None

start = (1, 2, 3,
         4, 0, 6,
         7, 5, 8)

path = solve(start)

if path:
    print("Solution found!")
    print("Number of moves:", len(path) - 1)

    for state in path:
        for i in range(0, 9, 3):
            print(state[i:i+3])
        print()
else:
    print("No solution found")
