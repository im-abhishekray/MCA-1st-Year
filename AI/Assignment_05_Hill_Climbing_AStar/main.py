import heapq

def hill_climbing_maximize():
    print("--- 5.1 Hill Climbing (Maximize f(x) = -(x-4)^2 + 16) ---")
    def f(x):
        return -((x - 4) ** 2) + 16

    curr_x = 0
    step = 0.5

    while True:
        curr_val = f(curr_x)
        left_val = f(curr_x - step)
        right_val = f(curr_x + step)

        if right_val > curr_val:
            curr_x += step
        elif left_val > curr_val:
            curr_x -= step
        else:
            break

    print(f"Optimal x found: {curr_x}, Max Value f(x): {f(curr_x)}")


def a_star_search(graph, heuristics, start, goal):
    pq = [(heuristics[start], 0, start, [start])]
    visited = {}

    while pq:
        f_val, g_val, curr, path = heapq.heappop(pq)

        if curr == goal:
            return path, g_val

        if curr in visited and visited[curr] <= g_val:
            continue
        visited[curr] = g_val

        for nbr, weight in graph.get(curr, []):
            new_g = g_val + weight
            new_f = new_g + heuristics.get(nbr, 0)
            heapq.heappush(pq, (new_f, new_g, nbr, path + [nbr]))

    return None, float('inf')


def solve_8_queens():
    print("\n--- 5.2 8-Queens Problem (A* / Heuristic Backtracking) ---")
    n = 8
    board = [-1] * n

    def is_safe(row, col):
        for prev_row in range(row):
            prev_col = board[prev_row]
            if prev_col == col or abs(prev_col - col) == abs(prev_row - row):
                return False
        return True

    def place(row=0):
        if row == n:
            return True
        for col in range(n):
            if is_safe(row, col):
                board[row] = col
                if place(row + 1):
                    return True
                board[row] = -1
        return False

    if place():
        print("8-Queens Solution (Col position per row 0 to 7):", board)
        print("Chessboard visualization (Q = Queen):")
        for r in range(n):
            line = "".join(" Q " if board[r] == c else " . " for c in range(n))
            print(line)


def main():
    hill_climbing_maximize()

    graph = {
        'A': [('B', 1), ('C', 4)],
        'B': [('D', 2), ('E', 5)],
        'C': [('E', 1)],
        'D': [('G', 3)],
        'E': [('G', 2)],
        'G': []
    }
    heuristics = {'A': 7, 'B': 6, 'C': 2, 'D': 3, 'E': 1, 'G': 0}

    print("\n--- 5.2 A* Search on Weighted Graph ---")
    path, cost = a_star_search(graph, heuristics, 'A', 'G')
    print(f"Optimal Path: {path} with Total Cost: {cost}")

    solve_8_queens()


if __name__ == "__main__":
    main()
