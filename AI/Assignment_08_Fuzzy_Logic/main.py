def tri_membership(x, a, b, c):
    if x <= a or x >= c:
        return 0.0
    elif a < x <= b:
        return (x - a) / (b - a)
    else:
        return (c - x) / (c - b)


def trap_membership(x, a, b, c, d):
    if x <= a or x >= d:
        return 0.0
    elif a < x <= b:
        return (x - a) / (b - a)
    elif b < x <= c:
        return 1.0
    else:
        return (d - x) / (d - c)


def fuzzy_room_controller(temp):
    mu_cold = trap_membership(temp, 0, 0, 15, 22)
    mu_warm = tri_membership(temp, 18, 26, 34)
    mu_hot = trap_membership(temp, 30, 38, 50, 50)

    print(f"\nFuzzy Memberships for Temp = {temp}°C:")
    print(f"  Cold degree: {mu_cold:.2f}")
    print(f"  Warm degree: {mu_warm:.2f}")
    print(f"  Hot degree:  {mu_hot:.2f}")

    fan_speeds = {"Off": 0, "Medium": 50, "Fast": 100}
    numerator = (mu_cold * fan_speeds["Off"]) + (mu_warm * fan_speeds["Medium"]) + (mu_hot * fan_speeds["Fast"])
    denominator = mu_cold + mu_warm + mu_hot

    fan_output = numerator / denominator if denominator > 0 else 0
    return fan_output


def main():
    print("--- 8.1 Fuzzy Sets & Membership Functions ---")
    val = 25
    print(f"Triangular Membership of {val} in range [15, 25, 35]:", tri_membership(val, 15, 25, 35))
    print(f"Trapezoidal Membership of {val} in range [10, 20, 30, 40]:", trap_membership(val, 10, 20, 30, 40))

    print("\n--- 8.2 Fuzzy Decision-Making (Fan Speed Control) ---")
    test_temps = [18, 27, 40]
    for t in test_temps:
        speed = fuzzy_room_controller(t)
        print(f"Calculated Fan Speed for {t}°C: {speed:.1f}%")


if __name__ == "__main__":
    main()
