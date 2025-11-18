# puzzle_bfs.py
from collections import deque

goal = "123456780"

def get_neighbors(state):
    idx = state.index("0")
    row, col = divmod(idx, 3)
    moves = []

    def swap(a, b):
        s = list(state)
        s[a], s[b] = s[b], s[a]
        return "".join(s)

    if row > 0: moves.append(swap(idx, idx-3))
    if row < 2: moves.append(swap(idx, idx+3))
    if col > 0: moves.append(swap(idx, idx-1))
    if col < 2: moves.append(swap(idx, idx+1))

    return moves

def bfs(start):
    queue = deque([start])
    visited = set([start])

    while queue:
        state = queue.popleft()
        print("State:", state)

        if state == goal:
            print("Goal reached!")
            return

        for n in get_neighbors(state):
            if n not in visited:
                visited.add(n)
                queue.append(n)

p = input("Enter 8-puzzle start state (9 digits, 0 for blank): ")
bfs(p)
......................................................................
# puzzle_dfs.py

goal = "123456780"
visited = set()

def get_neighbors(state):
    idx = state.index("0")
    row, col = divmod(idx, 3)
    moves = []

    def swap(a, b):
        arr = list(state)
        arr[a], arr[b] = arr[b], arr[a]
        return "".join(arr)

    if row > 0: moves.append(swap(idx, idx-3))
    if row < 2: moves.append(swap(idx, idx+3))
    if col > 0: moves.append(swap(idx, idx-1))
    if col < 2: moves.append(swap(idx, idx+1))

    return moves

def dfs(state):
    if state in visited:
        return False
    visited.add(state)

    print("State:", state)

    if state == goal:
        print("GOAL reached!")
        return True

    for n in get_neighbors(state):
        if dfs(n):
            return True
    return False

start = input("Enter 8-puzzle start state (9 digits, 0 for blank): ")
dfs(start)
