from collections import deque

GRAPH = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': ['F'],
    'F': []
}

def bfs(graph, start_node):
    visited = set()
    queue = deque([start_node])
    visited.add(start_node)
    traversal = []

    while queue:
        node = queue.popleft()
        traversal.append(node)
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
    return traversal

def dfs(graph, start_node):
    visited = set()
    traversal = []

    def dfs_recursive(node):
        visited.add(node)
        traversal.append(node)
        for neighbor in graph[node]:
            if neighbor not in visited:
                dfs_recursive(neighbor)

    dfs_recursive(start_node)
    return traversal

def main():
    print("Graph:", GRAPH)
    print("2.1 Breadth First Search (BFS) starting at 'A':", bfs(GRAPH, 'A'))
    print("2.2 Depth First Search (DFS) starting at 'A':", dfs(GRAPH, 'A'))

if __name__ == "__main__":
    main()
