import heapq
from collections import deque

def bidirectional_search(graph, start, goal):
    if start == goal:
        return [start]

    q_forward = deque([start])
    visited_f = {start: None}

    q_backward = deque([goal])
    visited_b = {goal: None}

    intersect_node = None

    while q_forward and q_backward:
        curr_f = q_forward.popleft()
        for nbr in graph.get(curr_f, []):
            if nbr not in visited_f:
                visited_f[nbr] = curr_f
                q_forward.append(nbr)
                if nbr in visited_b:
                    intersect_node = nbr
                    break
        if intersect_node:
            break

        curr_b = q_backward.popleft()
        for nbr in graph.get(curr_b, []):
            if nbr not in visited_b:
                visited_b[nbr] = curr_b
                q_backward.append(nbr)
                if nbr in visited_f:
                    intersect_node = nbr
                    break
        if intersect_node:
            break

    if not intersect_node:
        return None

    path_f = []
    curr = intersect_node
    while curr:
        path_f.append(curr)
        curr = visited_f[curr]
    path_f.reverse()

    path_b = []
    curr = visited_b[intersect_node]
    while curr:
        path_b.append(curr)
        curr = visited_b[curr]

    return path_f + path_b


def uniform_cost_search(weighted_graph, start, goal):
    pq = [(0, start, [start])]
    visited = {}

    while pq:
        cost, curr, path = heapq.heappop(pq)

        if curr in visited and visited[curr] <= cost:
            continue
        visited[curr] = cost

        if curr == goal:
            return path, cost

        for nbr, weight in weighted_graph.get(curr, []):
            if nbr not in visited or cost + weight < visited[nbr]:
                heapq.heappush(pq, (cost + weight, nbr, path + [nbr]))

    return None, float('inf')


def main():
    adj_graph = {
        'A': ['B', 'C'],
        'B': ['A', 'D', 'E'],
        'C': ['A', 'F'],
        'D': ['B'],
        'E': ['B', 'G'],
        'F': ['C', 'G'],
        'G': ['E', 'F']
    }
    print("--- 4.1 Bidirectional Search ---")
    b_path = bidirectional_search(adj_graph, 'A', 'G')
    print("Path from A to G:", b_path)

    weighted = {
        'S': [('A', 1), ('G', 12)],
        'A': [('B', 3), ('C', 1)],
        'B': [('D', 3)],
        'C': [('D', 1), ('G', 2)],
        'D': [('G', 3)],
        'G': []
    }
    print("\n--- 4.2 Uniform Cost Search (UCS) ---")
    ucs_path, ucs_cost = uniform_cost_search(weighted, 'S', 'G')
    print(f"Least Cost Path from S to G: {ucs_path} with Total Cost: {ucs_cost}")


if __name__ == "__main__":
    main()
