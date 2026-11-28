import os
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

OUTPUT_DIR = os.path.dirname(__file__)

def generate_plots():
    x = np.array([1, 2, 3, 4, 5])
    y = np.array([10, 24, 36, 42, 55])
    categories = ["A", "B", "C", "D"]
    values = [20, 35, 30, 45]

    fig, axes = plt.subplots(2, 2, figsize=(10, 8))

    axes[0, 0].plot(x, y, marker="o", color="blue", label="Trend")
    axes[0, 0].set_title("Line Plot")
    axes[0, 0].legend()

    axes[0, 1].scatter(x, y, color="red")
    axes[0, 1].set_title("Scatter Plot")

    axes[1, 0].bar(categories, values, color="green")
    axes[1, 0].set_title("Bar Plot")

    data = np.random.normal(loc=50, scale=10, size=100)
    axes[1, 1].hist(data, bins=10, color="orange", edgecolor="black")
    axes[1, 1].set_title("Histogram")

    plt.tight_layout()
    grid_path = os.path.join(OUTPUT_DIR, "plots_grid.png")
    plt.savefig(grid_path)
    plt.close()

    plt.figure(figsize=(6, 4))
    sns.boxplot(data=[y, [15, 20, 25, 30, 60]])
    plt.title("Box Plot")
    box_path = os.path.join(OUTPUT_DIR, "boxplot.png")
    plt.savefig(box_path)
    plt.close()

def main():
    generate_plots()
    print("Visualization plots created successfully!")

if __name__ == "__main__":
    main()
