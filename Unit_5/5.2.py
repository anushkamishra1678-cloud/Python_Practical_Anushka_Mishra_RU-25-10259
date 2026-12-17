
# Name: Anushka Mishra
# ERP ID: RU-25-10259
# Unit: 5
# Question Number: 5.2

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

data = {
    "Name": [
        "Aman", "Riya", "Rahul", "Priya", "Neha",
        "Rohit", "Ankit", "Sneha", "Karan", "Pooja",
        "Vikas", "Simran", "Arjun", "Meena", "Raj",
        "Nisha", "Varun", "Kavya", "Amit", "Diya"
    ],
    "Python": [95, 92, 88, 85, 82, 78, 75, 72, 70, 74,
               68, 65, 62, 60, 55, 52, 48, 45, 50, 40],
    "Java": [96, 90, 86, 84, 80, 76, 74, 70, 72, 75,
             66, 64, 60, 62, 53, 50, 46, 44, 48, 42],
    "Maths": [94, 95, 89, 86, 83, 79, 77, 73, 71, 76,
              69, 67, 63, 61, 56, 54, 49, 47, 51, 43],
    "English": [93, 91, 87, 83, 81, 77, 76, 74, 73, 78,
                67, 63, 61, 65, 54, 51, 47, 46, 49, 41],
    "Science": [97, 94, 90, 87, 84, 80, 78, 75, 74, 79,
                70, 68, 64, 63, 57, 55, 50, 48, 52, 44]
}

df = pd.DataFrame(data)

subjects = ["Python", "Java", "Maths", "English", "Science"]

# Calculate total marks and percentage
df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / len(subjects)

# Assign grades
def calculate_grade(percentage):
    if percentage >= 90:
        return "A"
    elif percentage >= 80:
        return "B"
    elif percentage >= 70:
        return "C"
    elif percentage >= 60:
        return "D"
    else:
        return "F"

df["Grade"] = df["Percentage"].apply(calculate_grade)

# Divide students into two groups for grouped bar chart
df["Group"] = ["Group A"] * 10 + ["Group B"] * 10

print("Student Performance Data:\n", df)
print("\nSubject-wise Average Marks:\n", df[subjects].mean())
print("\nStudent Total Marks:\n", df[["Name", "Total"]])
print("\nGrade Distribution:\n", df["Grade"].value_counts())

# 1. Grouped Bar Chart
group_averages = df.groupby("Group")[subjects].mean()

x = np.arange(len(subjects))
width = 0.35

fig, ax = plt.subplots(figsize=(10, 6))

bars1 = ax.bar(
    x - width / 2, group_averages.loc["Group A"],
    width, label="Group A"
)
bars2 = ax.bar(
    x + width / 2, group_averages.loc["Group B"],
    width, label="Group B"
)

ax.bar_label(bars1, fmt="%.1f", padding=2)
ax.bar_label(bars2, fmt="%.1f", padding=2)

ax.set_title("Subject-wise Average Marks Comparison")
ax.set_xlabel("Subjects")
ax.set_ylabel("Average Marks")
ax.set_xticks(x)
ax.set_xticklabels(subjects)
ax.legend()
ax.grid(axis="y", linestyle="--", alpha=0.5)

plt.tight_layout()
plt.savefig("bar_chart.png", dpi=300)
plt.show()
plt.close()

# 2. Pie Chart with Highest Grade Count Exploded
grade_counts = df["Grade"].value_counts().sort_index()
explode = [0.1 if count == grade_counts.max() else 0
           for count in grade_counts]

plt.figure(figsize=(8, 7))

plt.pie(
    grade_counts,
    labels=grade_counts.index,
    autopct="%1.1f%%",
    explode=explode,
    startangle=90
)

plt.title("Percentage Distribution of Student Grades")
plt.legend(grade_counts.index, title="Grades")
plt.tight_layout()
plt.savefig("pie_chart.png", dpi=300)
plt.show()
plt.close()

# 3. Histogram of Overall Percentages
plt.figure(figsize=(9, 5))

plt.hist(
    df["Percentage"],
    bins=6,
    edgecolor="black",
    label="Student Percentages"
)

plt.title("Distribution of Overall Student Percentages")
plt.xlabel("Overall Percentage")
plt.ylabel("Number of Students")
plt.legend()
plt.grid(axis="y", linestyle="--", alpha=0.5)

plt.tight_layout()
plt.savefig("histogram.png", dpi=300)
plt.show()
plt.close()

print("\nAll three charts saved successfully.")
