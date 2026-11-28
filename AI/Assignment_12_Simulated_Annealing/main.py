import random
import math

def cost_function(x):
    # Cost function with local and global minima
    return x**2 + 10 * math.sin(x)

def simulated_annealing(init_temp=100.0, cooling_rate=0.95, stopping_temp=0.01):
    current_x = random.uniform(-10, 10)
    current_cost = cost_function(current_x)
    best_x = current_x
    best_cost = current_cost

    temp = init_temp
    iteration = 0

    print("--- 12. Simulated Annealing Optimization ---")
    print(f"Initial Solution: x = {current_x:.4f}, Initial Cost: {current_cost:.4f}")

    while temp > stopping_temp:
        # Neighbor within [-1, 1] range
        neighbor_x = current_x + random.uniform(-1.0, 1.0)
        neighbor_cost = cost_function(neighbor_x)

        cost_diff = neighbor_cost - current_cost

        # Acceptance criterion (Metropolis)
        if cost_diff < 0 or random.random() < math.exp(-cost_diff / temp):
            current_x = neighbor_x
            current_cost = neighbor_cost

            if current_cost < best_cost:
                best_x = current_x
                best_cost = current_cost

        temp *= cooling_rate
        iteration += 1

    print(f"Total Iterations: {iteration}")
    print(f"Optimized Solution: x = {best_x:.4f}, Minimized Cost = {best_cost:.4f}")
    return best_x, best_cost

def main():
    simulated_annealing()

if __name__ == "__main__":
    main()
