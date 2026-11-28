def print_first_n(n):
    print(f"First {n} natural numbers:")
    for i in range(1, n + 1):
        print(i, end=" ")
    print()

def factorial_while(n):
    fact = 1
    i = 1
    while i <= n:
        fact *= i
        i += 1
    return fact

def demo_control_statements():
    print("Demo break (exit at 4):")
    for i in range(1, 10):
        if i == 4:
            break
        print(i, end=" ")
    print()

    print("Demo continue (skip 3):")
    for i in range(1, 6):
        if i == 3:
            continue
        print(i, end=" ")
    print()

    print("Demo pass:")
    for i in range(1, 4):
        if i == 2:
            pass
        print(i, end=" ")
    print()

def print_patterns():
    print("Pattern 1:")
    for i in range(1, 5):
        print("* " * i)

    print("Pattern 2 (Reverse):")
    for i in range(4, 0, -1):
        print("* " * i)

def demo_range():
    print("Steps of 5 (0 to 50):")
    for i in range(0, 51, 5):
        print(i, end=" ")
    print()

    print("Countdown 10 to 1:")
    for i in range(10, 0, -1):
        print(i, end=" ")
    print()

def main():
    print_first_n(5)
    print("Factorial of 5:", factorial_while(5))
    demo_control_statements()
    print_patterns()
    demo_range()

if __name__ == "__main__":
    main()
