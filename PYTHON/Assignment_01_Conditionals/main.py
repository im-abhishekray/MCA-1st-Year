def is_even_or_odd(n):
    return "Even" if n % 2 == 0 else "Odd"

def check_sign(n):
    if n > 0:
        return "Positive"
    elif n < 0:
        return "Negative"
    return "Zero"

def greatest_of_three(a, b, c):
    if a >= b and a >= c:
        return a
    elif b >= a and b >= c:
        return b
    return c

def is_leap_year(year):
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)

def calculate_grade(percentage):
    if percentage > 85:
        return "A grade"
    elif percentage >= 75:
        return "B grade"
    elif percentage >= 50:
        return "C grade"
    elif percentage >= 30:
        return "D grade"
    return "Fail"

def main():
    print("1. Even or Odd (7):", is_even_or_odd(7))
    print("2. Number Sign (-15):", check_sign(-15))
    print("3. Greatest among (10, 25, 15):", greatest_of_three(10, 25, 15))
    print("4. Is 2024 Leap Year?:", is_leap_year(2024))
    print("5. Grade for 78%:", calculate_grade(78))

if __name__ == "__main__":
    main()
