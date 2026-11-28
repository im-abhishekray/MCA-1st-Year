import os
import pandas as pd
import matplotlib.pyplot as plt

OUTPUT_DIR = os.path.dirname(__file__)

def main():
    data = {
        "StudentID": [1, 2, 3, 4, 5, 6],
        "Name": ["Aman", "Riya", "Sneha", "Kunal", "Pooja", "Vikram"],
        "Gender": ["M", "F", "F", "M", "F", "M"],
        "Math": [85, 78, 92, 45, 88, 38],
        "Science": [90, 82, 85, 50, 79, 42],
        "English": [88, 85, 90, 60, 84, 55],
        "History": [75, 80, 88, 55, 91, 40],
        "Attendance": [92, 95, 98, 70, 85, 65]
    }
    df = pd.DataFrame(data)

    print("--- 1. Data Head & Tail ---")
    print(df.head(3))
    print(df.tail(3))

    print("\n--- 2. Exploratory Data Analysis ---")
    subjects = ["Math", "Science", "English", "History"]
    print("Average Score per subject:\n", df[subjects].mean())

    df["Total"] = df[subjects].sum(axis=1)
    print("\nTop Students by Total Score:")
    print(df.sort_values(by="Total", ascending=False)[["Name", "Total"]].head(3))

    print("\nAverage Marks by Gender:")
    print(df.groupby("Gender")[subjects].mean())

    df["Result"] = df[subjects].apply(lambda row: "Pass" if all(m >= 40 for m in row) else "Fail", axis=1)
    print("\nStudent Results:")
    print(df[["Name", "Total", "Attendance", "Result"]])

    # Visualization
    avg_scores = df[subjects].mean()
    plt.figure(figsize=(6, 4))
    plt.bar(avg_scores.index, avg_scores.values, color="skyblue")
    plt.title("Average Marks per Subject")
    plt.ylabel("Marks")
    
    chart_path = os.path.join(OUTPUT_DIR, "subject_averages.png")
    plt.savefig(chart_path)
    plt.close()
    print(f"\nSaved visualization: {chart_path}")

if __name__ == "__main__":
    main()
