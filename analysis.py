# Student Performance Analysis
# Author: Sudharshan

import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
data = pd.read_csv("students.csv")

print("=== Student Data ===")
print(data)

# Basic statistics
print("\n=== Average Marks ===")
print(data[["math", "science", "english"]].mean())

# Add total & average columns
data["total"] = data["math"] + data["science"] + data["english"]
data["average"] = data["total"] / 3

print("\n=== Student Performance ===")
print(data[["name", "total", "average"]])

# Top performer
top_student = data.loc[data["total"].idxmax()]
print("\nTop Performer:")
print(top_student["name"], "-", top_student["total"])

# Visualization
plt.figure()
plt.bar(data["name"], data["average"])
plt.title("Average Marks of Students")
plt.xlabel("Student Name")
plt.ylabel("Average Marks")
plt.xticks(rotation=45)
plt.tight_layout()

plt.show()
