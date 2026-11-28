def list_operations():
    numbers = list(range(1, 11))
    print("Initial List:", numbers)

    numbers.append(11)
    numbers.insert(0, 0)
    print("After Append & Insert:", numbers)

    numbers[1] = 99
    del numbers[-1]
    print("After Update & Delete:", numbers)

    numbers.sort()
    print("Sorted List:", numbers)
    numbers.reverse()
    print("Reversed List:", numbers)

    print("Slice first 5:", numbers[:5])
    print("Slice every 2nd:", numbers[::2])

    even_squares = [x**2 for x in range(1, 11) if x % 2 == 0]
    print("Even Squares (Comprehension):", even_squares)

def tuple_operations():
    mixed = (1, "Python", 3.14)
    single = (5,)
    nested = (1, (2, 3), 4)

    a, b, c = mixed
    print("Unpacked Tuple:", a, b, c)
    print("Indexing nested tuple:", nested[1][0])
    print("Count of 1 in (1, 2, 1, 3):", (1, 2, 1, 3).count(1))
    print("Index of 'Python':", mixed.index("Python"))

def set_operations():
    raw_list = [1, 2, 2, 3, 4, 4, 5]
    num_set = set(raw_list)
    print("Set from list (duplicates removed):", num_set)

    num_set.add(6)
    num_set.remove(1)
    print("After Add & Remove:", num_set)

    other = {4, 5, 6, 7, 8}
    print("Union:", num_set.union(other))
    print("Intersection:", num_set.intersection(other))
    print("Difference:", num_set.difference(other))

    div_by_3_squares = {x**2 for x in range(1, 16) if x % 3 == 0}
    print("Squares divisible by 3 (Set Comprehension):", div_by_3_squares)

def main():
    print("=== List Operations ===")
    list_operations()
    print("\n=== Tuple Operations ===")
    tuple_operations()
    print("\n=== Set Operations ===")
    set_operations()

if __name__ == "__main__":
    main()
