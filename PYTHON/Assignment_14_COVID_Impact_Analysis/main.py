import os
import pandas as pd
import matplotlib.pyplot as plt

OUTPUT_DIR = os.path.dirname(__file__)

def main():
    data = {
        "State": ["Maharashtra", "Kerala", "Karnataka", "Tamil Nadu", "Delhi", "Maharashtra", "Kerala", "Karnataka"],
        "Date": ["2021-05-01", "2021-05-01", "2021-05-01", "2021-05-01", "2021-05-01", "2021-05-02", "2021-05-02", "2021-05-02"],
        "Confirmed": [60000, 35000, 40000, 20000, 25000, 62000, 37000, 42000],
        "Recovered": [55000, 30000, 35000, 18000, 24000, 58000, 32000, 38000],
        "Deaths": [800, 120, 300, 150, 250, 850, 130, 320],
        "Active": [4200, 4880, 4700, 1850, 750, 3150, 4870, 3680]
    }
    df = pd.DataFrame(data)

    print("--- 1. Load and Parse Date ---")
    df["Date"] = pd.to_datetime(df["Date"])
    print(df.info())

    print("\n--- 2. State-wise Total Statistics ---")
    state_summary = df.groupby("State")[["Confirmed", "Recovered", "Deaths"]].sum()
    print(state_summary)

    highest_impacted = state_summary["Confirmed"].idxmax()
    print(f"\nHighest impacted state: {highest_impacted}")

    # Visualization: State-wise Recovered Bar Chart
    plt.figure(figsize=(7, 4))
    plt.bar(state_summary.index, state_summary["Recovered"], color="teal")
    plt.title("State-wise Total Recovered Cases")
    plt.xlabel("State")
    plt.ylabel("Recovered Cases")
    plt.xticks(rotation=20)
    plt.tight_layout()
    
    chart_path = os.path.join(OUTPUT_DIR, "covid_recovered.png")
    plt.savefig(chart_path)
    plt.close()
    print(f"\nSaved chart: {chart_path}")

if __name__ == "__main__":
    main()
