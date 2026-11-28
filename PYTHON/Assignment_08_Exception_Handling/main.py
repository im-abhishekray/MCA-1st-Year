def demonstrate_exceptions():
    print("1. Division by zero:")
    try:
        result = 10 / 0
    except ZeroDivisionError as err:
        print("   Handled:", err)

    print("2. Invalid file access:")
    try:
        file = open("not_found.txt", "r")
        file.close()
    except FileNotFoundError as err:
        print("   Handled:", err)

    print("3. ValueError during type conversion:")
    try:
        value = int("abc")
    except ValueError as err:
        print("   Handled:", err)


def try_except_finally_demo():
    print("\n--- Try-Except-Finally Demo ---")
    try:
        num = 50
        den = 10
        print("Result:", num / den)
    except ZeroDivisionError as err:
        print("Error:", err)
    finally:
        print("Cleanup: This block always executes.")


def multiple_exceptions_demo():
    print("\n--- Multiple Exceptions Handling ---")
    items = [10, 20]
    try:
        val = items[5]
    except IndexError as err:
        print("Caught IndexError:", err)
    except TypeError as err:
        print("Caught TypeError:", err)
    except FileNotFoundError as err:
        print("Caught FileNotFoundError:", err)


def main():
    demonstrate_exceptions()
    try_except_finally_demo()
    multiple_exceptions_demo()


if __name__ == "__main__":
    main()
