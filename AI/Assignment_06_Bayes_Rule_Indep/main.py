def bayes_theorem(p_disease, p_pos_given_disease, p_pos_given_no_disease):
    p_no_disease = 1 - p_disease
    p_pos = (p_pos_given_disease * p_disease) + (p_pos_given_no_disease * p_no_disease)
    p_disease_given_pos = (p_pos_given_disease * p_disease) / p_pos
    return p_disease_given_pos, p_pos


def conditional_independence_demo():
    print("\n--- 6.2 Conditional Independence Demonstration ---")
    p_rain = 0.3
    p_traffic_given_rain = 0.8
    p_umbrella_given_rain = 0.9

    p_both_given_rain = p_traffic_given_rain * p_umbrella_given_rain
    print(f"P(Rain) = {p_rain}")
    print(f"P(Heavy Traffic | Rain) = {p_traffic_given_rain}")
    print(f"P(Carry Umbrella | Rain) = {p_umbrella_given_rain}")
    print(f"P(Traffic & Umbrella | Rain) = {p_both_given_rain:.4f}")
    print("Explanation: Given it is raining, Carrying an Umbrella and Heavy Traffic become conditionally independent.")


def main():
    print("--- 6.1 Bayes' Rule: Medical Diagnosis Example ---")
    p_d = 0.01
    p_pos_d = 0.95
    p_pos_nod = 0.05

    posterior, total_evidence = bayes_theorem(p_d, p_pos_d, p_pos_nod)
    print(f"Prior P(Disease): {p_d}")
    print(f"Likelihood P(Positive | Disease): {p_pos_d}")
    print(f"Total Evidence P(Positive Test): {total_evidence:.4f}")
    print(f"Posterior Probability P(Disease | Positive Test): {posterior:.4f} ({posterior*100:.2f}%)")

    conditional_independence_demo()


if __name__ == "__main__":
    main()
