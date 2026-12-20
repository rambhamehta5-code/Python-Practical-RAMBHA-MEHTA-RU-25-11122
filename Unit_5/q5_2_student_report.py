# Name: Rambha Mehta
# Roll Number: RU-25-11122
# Unit: Unit 5
# Question Number: Q5.2 - Multi-Chart Student Performance Report

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

def assign_grade(pct):
    if pct >= 85:
        return "A"
    elif pct >= 70:
        return "B"
    elif pct >= 55:
        return "C"
    elif pct >= 40:
        return "D"
    return "F"

def main():
    np.random.seed(42)
    subjects = ["Python", "Data Structures", "DBMS", "Maths", "Communication"]
    students = [f"Student_{i:02d}" for i in range(1, 21)]
    marks = np.random.randint(35, 98, size=(20, 5))

    df = pd.DataFrame(marks, columns=subjects)
    df.insert(0, "Name", students)
    df["Total"] = df[subjects].sum(axis=1)
    df["Percentage"] = df["Total"] / len(subjects)
    df["Grade"] = df["Percentage"].apply(assign_grade)

    print("Student Performance Summary (First 5 rows):")
    print(df.head())

    subject_avgs = df[subjects].mean()

    plt.figure(figsize=(8, 5))
    colors = ["#2b5c8f", "#3a8fb7", "#4fb3a9", "#f2a541", "#e06d53"]
    bars = plt.bar(subjects, subject_avgs, color=colors, edgecolor="black")
    for bar in bars:
        height = bar.get_height()
        plt.text(bar.get_x() + bar.get_width() / 2, height + 1, f"{height:.1f}", ha="center", va="bottom", fontweight="bold")
    plt.title("Average Marks per Subject")
    plt.xlabel("Subjects")
    plt.ylabel("Average Marks")
    plt.ylim(0, 100)
    plt.grid(axis="y", linestyle="--", alpha=0.6)
    plt.tight_layout()
    plt.savefig("subject_averages_bar.png", dpi=300)
    plt.close()

    grade_counts = df["Grade"].value_counts()
    explode = [0.1 if i == 0 else 0 for i in range(len(grade_counts))]
    plt.figure(figsize=(6, 6))
    plt.pie(grade_counts, labels=grade_counts.index, autopct="%1.1f%%", startangle=140, explode=explode, shadow=True)
    plt.title("Grade Distribution (%)")
    plt.legend(grade_counts.index, title="Grades", loc="best")
    plt.tight_layout()
    plt.savefig("grade_distribution_pie.png", dpi=300)
    plt.close()

    plt.figure(figsize=(8, 5))
    plt.hist(df["Percentage"], bins=8, color="#4a90e2", edgecolor="black", alpha=0.85, label="Student Percentages")
    plt.title("Distribution of Overall Percentages")
    plt.xlabel("Percentage (%)")
    plt.ylabel("Number of Students")
    plt.grid(axis="y", linestyle="--", alpha=0.6)
    plt.legend()
    plt.tight_layout()
    plt.savefig("percentage_distribution_hist.png", dpi=300)
    plt.close()

    print("\nCharts saved successfully: subject_averages_bar.png, grade_distribution_pie.png, percentage_distribution_hist.png")

if __name__ == "__main__":
    main()
