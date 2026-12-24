# Name: Rambha Mehta
# ERP No.: 11122
# Unit No.: 2

# Experiment 12: Water Jug Problem (4-litre and 3-litre jugs)
# Goal: obtain exactly 2 litres in either jug.

from collections import deque

def water_jug():
    start = (0, 0)
    queue = deque([(start, [start])])
    seen = {start}

    while queue:
        (a, b), path = queue.popleft()
        if a == 2 or b == 2:
            return path

        pour_ab = min(a, 3 - b)
        pour_ba = min(b, 4 - a)
        next_states = [
            (4, b), (a, 3), (0, b), (a, 0),
            (a - pour_ab, b + pour_ab),
            (a + pour_ba, b - pour_ba)
        ]

        for state in next_states:
            if state not in seen:
                seen.add(state)
                queue.append((state, path + [state]))
    return None

print("States (4L jug, 3L jug):")
for state in water_jug():
    print(state)
