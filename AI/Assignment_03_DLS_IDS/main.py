TREE = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F', 'G'],
    'D': [],
    'E': [],
    'F': [],
    'G': []
}

def dls(node, goal, limit, current_depth=0):
    if node == goal:
        return [node]
    if current_depth >= limit:
        return None

    for child in TREE.get(node, []):
        path = dls(child, goal, limit, current_depth + 1)
        if path is not None:
            return [node] + path
    return None

def ids(root, goal, max_depth):
    print("Iterative Deepening Search Steps:")
    for depth in range(max_depth + 1):
        print(f"Searching with depth limit = {depth}...")
        path = dls(root, goal, depth)
        if path:
            return path, depth
    return None, max_depth

def main():
    goal = 'F'
    print("--- 3.1 Depth Limited Search (DLS) ---")
    limit_1 = 1
    res1 = dls('A', goal, limit_1)
    print(f"DLS with limit {limit_1} for goal '{goal}':", "Found:" + str(res1) if res1 else "Not Found (Limit reached)")

    limit_2 = 2
    res2 = dls('A', goal, limit_2)
    print(f"DLS with limit {limit_2} for goal '{goal}':", "Found:" + str(res2) if res2 else "Not Found")

    print("\n--- 3.2 Iterative Deepening Search (IDS) ---")
    path, found_at = ids('A', goal, max_depth=4)
    if path:
        print(f"Goal '{goal}' successfully found at depth {found_at} with path: {path}")

if __name__ == "__main__":
    main()
