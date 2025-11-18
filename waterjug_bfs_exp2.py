# water_jug_bfs.py
from collections import deque

def bfs_water_jug(jug1_cap, jug2_cap, goal):
    visited = set()
    queue = deque()

    queue.append((0, 0))
    visited.add((0, 0))

    while queue:
        a, b = queue.popleft()
        print("State:", (a, b))

        if a == goal or b == goal:
            print("\nGOAL reached:", (a, b))
            return

        next_states = [
            (jug1_cap, b),
            (a, jug2_cap),
            (0, b),
            (a, 0)
        ]

        x = min(a, jug2_cap - b)
        next_states.append((a - x, b + x))

        y = min(b, jug1_cap - a)
        next_states.append((a + y, b - y))

        for s in next_states:
            if s not in visited:
                visited.add(s)
                queue.append(s)

jug1 = int(input("Enter Jug 1 capacity: "))
jug2 = int(input("Enter Jug 2 capacity: "))
goal = int(input("Enter goal amount: "))
bfs_water_jug(jug1, jug2, goal)

.......................................................

# water_jug_dfs.py

visited = set()

def dfs(a, b, jug1_cap, jug2_cap, goal):
    if (a, b) in visited:
        return False
    visited.add((a, b))

    print("State:", (a, b))

    if a == goal or b == goal:
        print("\nGOAL reached:", (a, b))
        return True

    next_states = [
        (jug1_cap, b),
        (a, jug2_cap),
        (0, b),
        (a, 0)
    ]

    x = min(a, jug2_cap - b)
    next_states.append((a - x, b + x))

    y = min(b, jug1_cap - a)
    next_states.append((a + y, b - y))

    for s in next_states:
        if dfs(s[0], s[1], jug1_cap, jug2_cap, goal):
            return True
    return False

jug1 = int(input("Enter Jug 1 capacity: "))
jug2 = int(input("Enter Jug 2 capacity: "))
goal = int(input("Enter goal amount: "))

dfs(0, 0, jug1, jug2, goal)
