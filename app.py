from flask import Flask, render_template, request
import pickle

app = Flask(__name__)

model = pickle.load(open("student_model.pkl", "rb"))

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():

    reading = float(request.form["reading"])
    writing = float(request.form["writing"])

    prediction = model.predict([[reading, writing]])

    return render_template(
        "index.html",
        prediction_text=f"Predicted Math Score: {prediction[0]:.2f}"
    )

if __name__ == "__main__":
    app.run(debug=True)