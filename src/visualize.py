import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/StudentsPerformance.csv")

plt.hist(df["reading score"], bins=10)

plt.title("Reading Score Distribution")
plt.xlabel("Reading Score")
plt.ylabel("Number of Students")

plt.show()