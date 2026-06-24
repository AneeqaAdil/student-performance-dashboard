import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("data/student_marks.csv")

print(data)
print("\n--- STUDENT PERFORMANCE SUMMARY ---")
print("Topper:", data.loc[data["Marks"].idxmax(), "Student"])
print("Highest Marks:", data["Marks"].max())
print("Lowest Scorer:", data.loc[data["Marks"].idxmin(), "Student"])
print("Lowest Marks:", data["Marks"].min())
print("Class Average:", round(data["Marks"].mean(), 2))
print("Total Students:", len(data))

plt.figure(figsize=(10, 6))

bars = plt.bar(
    data["Student"],
    data["Marks"],
    color="skyblue"
)

plt.xlabel("Students")
plt.ylabel("Marks")
plt.title("Student Marks Comparison")
plt.ylim(0, 100)
plt.grid(axis="y")

for bar in bars:
    height = bar.get_height()
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        height + 1,
        str(int(height)),
        ha="center"
    )

plt.savefig("outputs/student_marks_bar_chart.png")
plt.show()

plt.figure(figsize=(10, 6))

bars = plt.barh(
    data["Student"],
    data["Marks"],
    color="orange"
)

plt.xlabel("Marks")
plt.ylabel("Students")
plt.title("Student Marks Comparison — Horizontal View")
plt.xlim(0, 100)
plt.grid(axis="x")

for bar in bars:
    width = bar.get_width()
    plt.text(
        width + 1,
        bar.get_y() + bar.get_height() / 2,
        str(int(width)),
        va="center"
    )

plt.savefig("outputs/student_marks_horizontal_bar_chart.png")
plt.show()

def get_performance_category(mark):
    if mark >= 90:
        return "Excellent"
    elif mark >= 75:
        return "Good"
    else:
        return "Needs Improvement"


data["Performance Category"] = data["Marks"].apply(get_performance_category)

print("\n--- PERFORMANCE CATEGORY COUNTS ---")
print(data["Performance Category"].value_counts())

category_counts = data["Performance Category"].value_counts()

plt.figure(figsize=(8, 6))

plt.pie(
    category_counts,
    labels=category_counts.index,
    autopct="%1.1f%%",
    explode=[0.1, 0, 0]
)

plt.title("Student Performance Distribution")
plt.axis("equal")

plt.savefig("outputs/student_performance_pie_chart.png")
plt.show()
