import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Show all columns neatly in the IDLE shell
pd.set_option("display.width", 200)
pd.set_option("display.max_columns", None)

# ---------------------------------------------------------------
# 1. Create the dataset (no CSV file needed)
#    Replace these rows with the data from your lab manual if different.
# ---------------------------------------------------------------
data = {
    "Student_ID": ["S101", "S102", "S103", "S104", "S105", "S106", "S107",
                   "S108", "S109", "S110", "S111", "S112", "S113", "S114",
                   "S115", "S116", "S117", "S118", "S119", "S120", "S121",
                   "S121"],
    "Name": ["Aarav", "Diya", "Kavin", "Meera", "Arjun", "Nisha", "Rahul",
             "Sneha", "Vikram", "Priya", "Karthik", "Anitha", "Suresh",
             "Divya", "Manoj", "Lakshmi", "Gokul", "Harini", "Pranav",
             "Revathi", "Dinesh", "Dinesh"],
    "Department": ["CSE", "ECE", "CSE", "IT", "ECE", "IT", "CSE", "ECE",
                   "IT", "CSE", "ECE", "IT", "CSE", "ECE", "IT", "CSE",
                   None, "ECE", "IT", "CSE", "ECE", "ECE"],
    "Attendance_Percentage": [92, 85, 78, 96, np.nan, 88, 65, 90, np.nan,
                              82, 70, 94, 55, np.nan, 76, 89, 81, 73, 68,
                              91, 60, 60],
    "Assignment_Score": [88, 76, 81, 93, 72, 84, 58, 91, 45, 77, 66, 90, 40,
                         83, 72, 95, 79, np.nan, 62, 87, 52, 52],
    "Exam_Score": [91, 82, 79, 95, 75, 86, 62, 89, 48, 80, 69, 92, 44, 85,
                   70, 93, 77, 68, np.nan, 90, 55, 55],
}
df = pd.DataFrame(data)

# ---------------------------------------------------------------
# 2. Explore the original dataset
# ---------------------------------------------------------------
print("\n----- ORIGINAL DATASET -----")
print(df.head())

print("\nDataset Shape:", df.shape)

print("\n----- MISSING VALUES -----")
print(df.isnull().sum())

print("\nDuplicate Records:", df.duplicated().sum())

# ---------------------------------------------------------------
# 3. Clean the data
# ---------------------------------------------------------------
# Handle missing numerical values (fill with the column mean)
num_cols = df.select_dtypes(include=["number"]).columns
for col in num_cols:
    df[col] = df[col].fillna(df[col].mean())

# Handle missing categorical values (fill with the most frequent value)
cat_cols = df.select_dtypes(exclude="number").columns
for col in cat_cols:
    df[col] = df[col].fillna(df[col].mode()[0])

# Remove duplicate records
df = df.drop_duplicates()

# Calculate average score
df["Average_Score"] = df[["Assignment_Score", "Exam_Score"]].mean(axis=1)

# Classify student performance
df["Performance"] = pd.cut(
    df["Average_Score"],
    bins=[-1, 50, 70, 85, 100],
    labels=["Needs Improvement", "Average", "Good", "Excellent"]
)

print("\n----- CLEANED DATASET -----")
print(df.head(10))

print("\nCleaned Dataset Shape:", df.shape)

# ---------------------------------------------------------------
# 4. Statistical analysis
# ---------------------------------------------------------------
print("\n----- STATISTICAL SUMMARY -----")
print(df.describe().round(2))

# Department-wise analysis
dept_analysis = df.groupby("Department")["Exam_Score"].mean()

print("\n----- DEPARTMENT-WISE AVERAGE -----")
print(dept_analysis.round(2))

# Performance distribution
print("\n----- PERFORMANCE DISTRIBUTION -----")
print(df["Performance"].value_counts())

# ---------------------------------------------------------------
# 5. Visualizations
#    Close each chart window to move on to the next one.
# ---------------------------------------------------------------
# Visualization 1: Department-wise average score
plt.figure(figsize=(8, 5))
dept_analysis.plot(kind="bar", color="skyblue", edgecolor="black")
plt.title("Department-wise Average Exam Score")
plt.xlabel("Department")
plt.ylabel("Average Exam Score")
plt.xticks(rotation=0)
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.tight_layout()
plt.show()

# Visualization 2: Student performance distribution
plt.figure(figsize=(8, 5))
df["Performance"].value_counts().plot(
    kind="bar",
    color="orange",
    edgecolor="black"
)
plt.title("Student Performance Distribution")
plt.xlabel("Performance Category")
plt.ylabel("Number of Students")
plt.xticks(rotation=15)
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.tight_layout()
plt.show()

print("\nData Cleaning and EDA Completed Successfully!")
