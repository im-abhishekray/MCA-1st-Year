import heapq
import random
import math
import time

GRAPH = {
    'A': [('B', 2), ('C', 4)],
    'B': [('D', 7), ('E', 3)],
    'C': [('E', 1), ('F', 5)],
    'D': [('G', 1)],
    'E': [('G', 2)],
    'F': [('G', 3)],
    'G': []
}
HEURISTICS = {'A': 5, 'B': 4, 'C': 3, 'D': 1, 'E': 2, 'F': 3, 'G': 0}

def a_star_cost_opt(graph, heuristics, start='A', goal='G'):
    start_time = time.time()
    pq = [(heuristics[start], 0, start, [start])]
    nodes_explored = 0

    while pq:
        f_cost, g_cost, node, path = heapq.heappop(pq)
        nodes_explored += 1

        if node == goal:
            duration = (time.time() - start_time) * 1000
            return path, g_cost, nodes_explored, duration

        for nbr, weight in graph.get(node, []):
            new_g = g_cost + weight
            new_f = new_g + heuristics.get(nbr, 0)
            heapq.heappush(pq, (new_f, new_g, nbr, path + [nbr]))

    return None, float('inf'), nodes_explored, 0

def simulated_annealing_path(graph, start='A', goal='G', init_temp=100.0, cooling_rate=0.9):
    start_time = time.time()
    iterations = 0

    def generate_random_path():
        curr = start
        p = [curr]
        c = 0
        while curr != goal:
            nbrs = graph.get(curr, [])
            if not nbrs:
                return None, float('inf')
            nxt, cost = random.choice(nbrs)
            p.append(nxt)
            c += cost
            curr = nxt
        return p, c

    best_p, best_c = None, float('inf')
    while best_p is None:
        best_p, best_c = generate_random_path()

    temp = init_temp
    curr_p, curr_c = best_p, best_c

    while temp > 0.1:
        iterations += 1
        cand_p, cand_c = generate_random_path()
        if cand_p:
            diff = cand_c - curr_c
            if diff < 0 or random.random() < math.exp(-diff / temp):
                curr_p, curr_c = cand_p, cand_c
                if curr_c < best_c:
                    best_p, best_c = curr_p, curr_c
        temp *= cooling_rate

    duration = (time.time() - start_time) * 1000
    return best_p, best_c, iterations, duration

def main():
    print("--- 13. Performance Comparison: A* Search vs Simulated Annealing ---")
    astar_path, astar_cost, astar_nodes, astar_time = a_star_cost_opt(GRAPH, HEURISTICS)
    sa_path, sa_cost, sa_iters, sa_time = simulated_annealing_path(GRAPH)

    print("\n[A* Search Results]")
    print(f"  Path: {astar_path}")
    print(f"  Cost: {astar_cost}")
    print(f"  Nodes Explored: {astar_nodes}")
    print(f"  Execution Time: {astar_time:.3f} ms")

    print("\n[Simulated Annealing Results]")
    print(f"  Path: {sa_path}")
    print(f"  Cost: {sa_cost}")
    print(f"  Iterations: {sa_iters}")
    print(f"  Execution Time: {sa_time:.3f} ms")

    print("\n=== Analysis ===")
    print("A* Search provides deterministic optimal cost using heuristic estimates.")
    print("Simulated Annealing explores stochastically with temperature cooling to avoid local minima.")

if __name__ == "__main__":
    main()
