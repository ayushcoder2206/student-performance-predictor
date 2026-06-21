import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/StudentsPerformance.csv")

print(df.describe())

plt.hist(df["math score"], bins=10)
plt.title("Math Score Distribution")
plt.xlabel("Math Score")
plt.ylabel("Number of Students")
plt.show()