from collections import deque

def water_jug_state_space():
    print("--- 1.1 State Space Search (Water Jug Problem: 4L & 3L to get 2L) ---")
    start = (0, 0)
    goal_amount = 2
    visited = set()
    queue = deque([[start]])

    while queue:
        path = queue.popleft()
        x, y = path[-1]

        if x == goal_amount:
            print("Found Solution Path:")
            for step in path:
                print(f"Jug 4L: {step[0]}L, Jug 3L: {step[1]}L")
            return

        visited.add((x, y))

        rules = [
            (4, y),
            (x, 3),
            (0, y),
            (x, 0),
            (x - min(x, 3 - y), y + min(x, 3 - y)),
            (x + min(y, 4 - x), y - min(y, 4 - x))
        ]

        for state in rules:
            if state not in visited:
                visited.add(state)
                queue.append(path + [state])


def production_system():
    print("\n--- 1.2 Production System (Rule-based Decision) ---")
    facts = {"fever", "cough"}
    rules = [
        ({"fever", "cough", "fatigue"}, "Possible Flu"),
        ({"fever", "cough"}, "Possible Common Cold"),
        ({"fever"}, "General Fever"),
    ]

    print("Working Memory (Known Facts):", facts)
    for condition, diagnosis in rules:
        if condition.issubset(facts):
            print(f"Fired Rule: IF {condition} THEN Diagnosis = {diagnosis}")
            break


def main():
    water_jug_state_space()
    production_system()


if __name__ == "__main__":
    main()
