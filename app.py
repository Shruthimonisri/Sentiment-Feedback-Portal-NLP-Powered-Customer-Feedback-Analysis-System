from flask import Flask, render_template, request
import pickle
import mysql.connector

app = Flask(__name__)

# Load VADER sentiment analyzer
with open("sentiment_model.pkl", "rb") as f:
    sia = pickle.load(f)

def analyze(text):
    score = sia.polarity_scores(text)["compound"]
    if score >= 0.05:
        return "Positive"
    elif score <= -0.05:
        return "Negative"
    else:
        return "Neutral"

# Database connection
def get_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="shruthi123",
        database="sentiment_db"
    )

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    feedback = request.form["feedback"]
    sentiment = analyze(feedback)

    db = get_db()
    cur = db.cursor()
    cur.execute(
        "INSERT INTO feedback (feedback_text, sentiment) VALUES (%s, %s)",
        (feedback, sentiment)
    )
    db.commit()
    cur.close()
    db.close()

    return render_template("result.html", feedback=feedback, sentiment=sentiment)

if __name__ == "__main__":
    app.run(debug=True)
