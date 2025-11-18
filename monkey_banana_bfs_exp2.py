# monkey_banana_bfs.py
from collections import deque

places = ["door", "window", "middle"]

def bfs_monkey():
    start = ("door", "window", False)
    queue = deque([start])
    visited = set([start])

    while queue:
        state = queue.popleft()
        mpos, bpos, onbox = state
        print("State:", state)

        if onbox and mpos == "middle":
            print("\nGOAL: Monkey gets banana!")
            return

        next_states = []

        for p in places:
            next_states.append((p, bpos, onbox))

        if mpos == bpos:
            next_states.append((mpos, "middle", onbox))
            next_states.append((mpos, bpos, True))

        for s in next_states:
            if s not in visited:
                visited.add(s)
                queue.append(s)

bfs_monkey()
.........................................................
# monkey_banana_dfs.py

visited = set()
places = ["door", "window", "middle"]

def dfs(state):
    mpos, bpos, onbox = state

    if state in visited:
        return False
    visited.add(state)

    print("State:", state)

    if onbox and mpos == "middle":
        print("\nGOAL: Monkey gets banana!")
        return True

    next_states = []

    for p in places:
        next_states.append((p, bpos, onbox))

    if mpos == bpos:
        next_states.append((mpos, "middle", onbox))
        next_states.append((mpos, bpos, True))

    for ns in next_states:
        if dfs(ns):
            return True
    return False

dfs(("door", "window", False))
