def selection_sort(arr):
    a = arr.copy()
    n = len(a)
    print("\n--- Selection Sort Process ---")
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if a[j] < a[min_idx]:
                min_idx = j
        a[i], a[min_idx] = a[min_idx], a[i]
        print(f"Step {i + 1}: {a}")
    return a

def bubble_sort(arr):
    a = arr.copy()
    n = len(a)
    print("\n--- Bubble Sort Process ---")
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                swapped = True
        print(f"Pass {i + 1}: {a}")
        if not swapped:
            break
    return a

def main():
    sample_list = [64, 25, 12, 22, 11]
    print("Original List:", sample_list)

    sorted_selection = selection_sort(sample_list)
    sorted_bubble = bubble_sort(sample_list)

    print("\n=== Comparison ===")
    print("Selection Sorted:", sorted_selection)
    print("Bubble Sorted:   ", sorted_bubble)

if __name__ == "__main__":
    main()
