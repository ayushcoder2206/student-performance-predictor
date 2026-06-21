import pandas as pd
import pickle

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

df = pd.read_csv("data/StudentsPerformance.csv")

X = df[["reading score", "writing score"]]
y = df["math score"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = LinearRegression()
model.fit(X_train, y_train)

with open("student_model.pkl", "wb") as file:
    pickle.dump(model, file)

print("Model Saved Successfully!")