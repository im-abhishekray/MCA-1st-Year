import random

P_BURGLARY = 0.01
P_EARTHQUAKE = 0.02

P_ALARM = {
    (True, True): 0.95,
    (True, False): 0.94,
    (False, True): 0.29,
    (False, False): 0.001
}

def joint_prob(b, e, a):
    p_b = P_BURGLARY if b else (1 - P_BURGLARY)
    p_e = P_EARTHQUAKE if e else (1 - P_EARTHQUAKE)
    p_a_given = P_ALARM[(b, e)] if a else (1 - P_ALARM[(b, e)])
    return p_b * p_e * p_a_given

def exact_inference_p_b_given_alarm(alarm_state=True):
    p_alarm = 0.0
    p_b_and_alarm = 0.0

    for b in [True, False]:
        for e in [True, False]:
            prob = joint_prob(b, e, alarm_state)
            p_alarm += prob
            if b:
                p_b_and_alarm += prob

    return p_b_and_alarm / p_alarm

def approximate_inference_rejection_sampling(n_samples=50000):
    alarm_count = 0
    burglary_and_alarm_count = 0

    for _ in range(n_samples):
        b = random.random() < P_BURGLARY
        e = random.random() < P_EARTHQUAKE
        a = random.random() < P_ALARM[(b, e)]

        if a:
            alarm_count += 1
            if b:
                burglary_and_alarm_count += 1

    return burglary_and_alarm_count / alarm_count if alarm_count > 0 else 0

def main():
    print("--- 7.1 Bayesian Network: Burglary & Earthquake -> Alarm ---")
    print(f"P(Burglary=True): {P_BURGLARY}")
    print(f"P(Earthquake=True): {P_EARTHQUAKE}")

    print("\n--- 7.2 Exact Inference ---")
    exact_val = exact_inference_p_b_given_alarm(True)
    print(f"Exact P(Burglary | Alarm=True): {exact_val:.4f} ({exact_val*100:.2f}%)")

    print("\n--- 7.3 Approximate Inference (Rejection Sampling) ---")
    approx_val = approximate_inference_rejection_sampling(50000)
    print(f"Approx P(Burglary | Alarm=True): {approx_val:.4f} ({approx_val*100:.2f}%)")

if __name__ == "__main__":
    main()
