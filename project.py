from flask import Flask, render_template, request
import os
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import joblib
app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/upload", methods=["GET", "POST"])
def upload():
    if request.method == "POST":
        file = request.files["dataset"]

        if file.filename != "":
            filepath = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
            file.save(filepath)
            return f"Dataset uploaded successfully!<br>Saved as: {filepath}"

    return render_template("upload.html")
@app.route("/train")
def train():
    files = os.listdir("uploads")

    if not files:
        return "No dataset found. Please upload a dataset first."

    filepath = os.path.join("uploads", files[0])

    data = pd.read_csv(filepath)

    X = data.iloc[:, :-1]
    y = data.iloc[:, -1]

    model = RandomForestClassifier()
    model.fit(X, y)

    joblib.dump(model, "model.pkl")

    return "Model trained successfully!"
if __name__ == "__main__":
    app.run(debug=True)