import os
import pandas as pd
import matplotlib.pyplot as plt

# 1. Load dataset from the same folder as this script
file_path = os.path.join(os.path.dirname(__file__), "experiment_8_student_performance.csv")
df = pd.read_csv(file_path)

print("Missing values:\n", df.isnull().sum())
print("Duplicates:", df.duplicated().sum())

# 2. Clean data (fill missing values & drop duplicates)
df = df.fillna(df.median(numeric_only=True))
df["Department"] = df["Department"].fillna(df["Department"].mode())
df = df.drop_duplicates()

# 3. Create new columns
df["Average_Score"] = df[["Assignment_Score", "Exam_Score"]].mean(axis=1)
df["Performance"] = pd.cut(
    df["Average_Score"],
    bins=[-1, 50, 70, 85, 100],
    labels=["Needs Improvement", "Average", "Good", "Excellent"]
)

# 4. Summary & Analysis
print("\nCleaned Dataset:\n", df.head())
print("\nSummary:\n", df.describe().round(2))

dept_avg = df.groupby("Department")["Exam_Score"].mean()
print("\nDepartment Average:\n", dept_avg.round(2))
print("\nPerformance Counts:\n", df["Performance"].value_counts())

# 5. Visualizations
dept_avg.plot(kind="bar", title="Department-wise Average Exam Score", color="skyblue", edgecolor="black", rot=0)
plt.ylabel("Average Exam Score")
plt.tight_layout()
plt.show()

df["Performance"].value_counts().plot(kind="bar", title="Student Performance Distribution", color="orange", edgecolor="black", rot=15)
plt.ylabel("Number of Students")
plt.tight_layout()
plt.show()
 