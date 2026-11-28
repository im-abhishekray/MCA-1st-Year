import os
import pandas as pd

def main():
    data = {
        "Roll": [101, 102, 103, 104, 105],
        "Name": ["Aman", "Priya", "Rahul", "Sneha", "Karan"],
        "Department": ["MCA", "BTech", "MCA", "BTech", "MCA"],
        "Marks": [85, None, 92, 70, 78]
    }
    df = pd.DataFrame(data)
    csv_path = "students.csv"
    df.to_csv(csv_path, index=False)

    print("--- 1. Read Data ---")
    loaded_df = pd.read_csv(csv_path)
    print(loaded_df)
    print("\nShape:", loaded_df.shape)
    print("\nColumns:", list(loaded_df.columns))

    print("\n--- 2. Data Cleaning ---")
    print("Null check:\n", loaded_df.isnull().sum())
    filled_df = loaded_df.fillna({"Marks": loaded_df["Marks"].mean()})
    print("\nFilled missing marks with mean:\n", filled_df)

    print("\n--- 3. Filtering & Aggregation ---")
    high_scorers = filled_df[filled_df["Marks"] > 75]
    print("Students with Marks > 75:\n", high_scorers)

    print("\nDepartment-wise average marks:")
    summary = filled_df.groupby("Department")["Marks"].agg(["count", "mean", "max"])
    print(summary)

    if os.path.exists(csv_path):
        os.remove(csv_path)

if __name__ == "__main__":
    main()
