import pandas as pd
import matplotlib.pyplot as plt

df=pd.read_csv("student_marks_extended.csv")

# ==================================================
# GRAPH 1: Average Marks for Each Subject
# ==================================================

Subject=["Math", "Python", "DBMS"]

average_marks=(df[["Math","Python","DBMS"]].mean())
plt.figure(figsize=(8, 5))
plt.bar(Subject,average_marks)
plt.xlabel("Subjects")
plt.ylabel("Marks")
plt.title("Average Mark for Each Students")
plt.show()



# ==================================================
# GRAPH 2: Line Graph Comparing Each Student's Marks
# ==================================================

plt.figure(figsize=(12, 6))
plt.plot(df["Student"], df["Math"], marker="o", label="Math")
plt.plot(df["Student"], df["Python"], marker="o", label="Python")
plt.plot(df["Student"], df["DBMS"], marker="o", label="DBMS")

plt.title("Student Marks Comparison")
plt.xlabel("Students")
plt.ylabel("Marks")

plt.xticks(rotation=45)
plt.legend()
plt.show()

# ==================================================
# GRAPH 3: Study Hours → Python Marks
# ==================================================
plt.figure(figsize=(8, 5))
plt.scatter(df["Study_Hours"], df["Python"])
plt.xlabel("Study Hours")
plt.ylabel("Python Marks")
plt.title("Study Hours Vs Python Marks")
plt.show()


# ==================================================
# GRAPH 4: Student with Highest Total Marks
# ==================================================

df["Total"] = df[["Math", "Python", "DBMS"]].sum(axis=1)

top_student = df.loc[df["Total"].idxmax()]


print("Student with highest total marks:")
print(top_student["Student"])
print("Total Marks:", top_student["Total"])

plt.figure(figsize=(6, 5))


plt.bar(top_student["Student"], top_student["Total"])
plt.title("Highest Total Marks")
plt.xlabel("Student")
plt.ylabel("Total Marks")

plt.show()