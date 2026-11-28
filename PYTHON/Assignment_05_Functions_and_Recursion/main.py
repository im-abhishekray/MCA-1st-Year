def square(num):
    return num * num

def rect_area(length, breadth=5):
    return length * breadth

def print_employee(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

def sum_and_product(a, b):
    return (a + b, a * b)

def fact_rec(n):
    if n <= 1:
        return 1
    return n * fact_rec(n - 1)

def fib_rec(n):
    if n <= 0:
        return 0
    elif n == 1:
        return 1
    return fib_rec(n - 1) + fib_rec(n - 2)

def power_rec(x, n):
    if n == 0:
        return 1
    return x * power_rec(x, n - 1)

def main():
    print("Square of 6:", square(6))
    print("Rectangle Area (default breadth=5):", rect_area(10))
    print("Rectangle Area (custom breadth=8):", rect_area(10, 8))

    print("\nEmployee Details:")
    print_employee(name="Rahul", role="Developer", exp="3 Years")

    s, p = sum_and_product(4, 5)
    print(f"\nSum: {s}, Product: {p}")

    print("\n=== Recursion ===")
    print("Factorial(5):", fact_rec(5))
    print("7th Fibonacci number:", fib_rec(7))
    print("2 raised to power 5 (2^5):", power_rec(2, 5))

if __name__ == "__main__":
    main()
