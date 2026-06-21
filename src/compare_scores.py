import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/StudentsPerformance.csv")

plt.scatter(df["math score"], df["reading score"])

plt.title("Math Score vs Reading Score")
plt.xlabel("Math Score")
plt.ylabel("Reading Score")

plt.show()