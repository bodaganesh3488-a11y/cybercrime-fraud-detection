from flask import Flask, render_template, request, redirect, url_for, session
import sqlite3
import os
import pandas as pd
import joblib
from sklearn.ensemble import RandomForestClassifier

app = Flask(__name__)
app.secret_key = "cybercrime123"

UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


# ---------------- HOME ----------------

@app.route("/")
def home():
    return redirect(url_for("login"))


# ---------------- LOGIN ----------------

@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        # Admin Login
        if username == "admin" and password == "admin123":
            session["user"] = username
            session["role"] = "admin"
            return redirect(url_for("admin_dashboard"))

        # User Login
        conn = sqlite3.connect("cybercrime.db")
        cursor = conn.cursor()

        cursor.execute(
            "SELECT * FROM users WHERE username=? AND password=?",
            (username, password)
        )

        user = cursor.fetchone()
        conn.close()

        if user:
            session["user"] = username
            session["role"] = "user"
            return redirect(url_for("dashboard"))

        return "Invalid Username or Password"

    return render_template("login.html")


# ---------------- REGISTER ----------------

@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        conn = sqlite3.connect("cybercrime.db")
        cursor = conn.cursor()

        try:
            cursor.execute(
                "INSERT INTO users(username, password, role) VALUES (?, ?, ?)",
                (username, password, "user")
            )

            conn.commit()

        except:
            conn.close()
            return "Username already exists!"

        conn.close()
        return redirect(url_for("login"))

    return render_template("register.html")


# ---------------- ADMIN DASHBOARD ----------------

@app.route("/admin_dashboard")
def admin_dashboard():

    if session.get("role") != "admin":
        return redirect(url_for("login"))

    return render_template("admin_dashboard.html")


# ---------------- USER DASHBOARD ----------------

@app.route("/dashboard")
def dashboard():

    if session.get("role") != "user":
        return redirect(url_for("login"))

    return render_template("user_dashboard.html")



# ---------------- DATASET UPLOAD ----------------

@app.route("/upload", methods=["GET", "POST"])
def upload():

    if request.method == "POST":

        file = request.files["dataset"]

        if file.filename != "":
            filepath = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
            file.save(filepath)

            return "Dataset Uploaded Successfully!"

    return render_template("upload.html")


# ---------------- TRAIN MODEL ----------------

@app.route("/train")
def train():

    files = os.listdir("uploads")

    if not files:
        return "No dataset found. Please upload a dataset first."

    filepath = os.path.join("uploads", files[0])

    data = pd.read_csv(filepath)
    data = data.sample(10000, random_state=42)

    X = data.iloc[:, :-1]
    y = data.iloc[:, -1]

    model = RandomForestClassifier(
        n_estimators=10,
        random_state=42
    )

    model.fit(X, y)

    joblib.dump(model, "model.pkl")

    return "Model Trained Successfully!"


# ---------------- PREDICT ----------------

@app.route("/predict", methods=["GET", "POST"])
def predict():

    if request.method == "POST":

        amount = float(request.form["amount"])

        model = joblib.load("model.pkl")

        data = [[0] * 30]
        data[0][29] = amount

        prediction = model.predict(data)

        if prediction[0] == 1:
            result = "Fraud Detected!"
        else:
            result = "Not Fraud."

        return render_template("result.html", result=result)

    return render_template("predict.html")


# ---------------- MESSAGE DETECTION ----------------

@app.route("/message", methods=["GET", "POST"])
def message():

    if "user" not in session:
        return redirect(url_for("login"))

    if request.method == "POST":

        text = request.form["message"]

        model = joblib.load("spam_model.pkl")
        vectorizer = joblib.load("vectorizer.pkl")

        text_vector = vectorizer.transform([text])

        prediction = model.predict(text_vector)

        if prediction[0] == 1:
            result = "🚨 Fraud / Spam Message"
        else:
            result = "✅ Safe Message"

        return render_template("message.html", result=result)

    return render_template("message.html")


# ---------------- LOGOUT ----------------

@app.route("/logout")
def logout():

    session.pop("user", None)
    session.pop("role", None)

    return redirect(url_for("login"))
    

# ---------------- VIEW USERS ----------------

@app.route("/view_users")
def view_users():

    if session.get("role") != "admin":
        return redirect(url_for("login"))

    conn = sqlite3.connect("cybercrime.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM users")
    users = cursor.fetchall()

    conn.close()

    return render_template("users.html", users=users)


# ---------------- DELETE USER ----------------

@app.route("/delete_user/<int:user_id>")
def delete_user(user_id):

    if session.get("role") != "admin":
        return redirect(url_for("login"))

    conn = sqlite3.connect("cybercrime.db")
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM users WHERE id=? AND role!='admin'",
        (user_id,)
    )

    conn.commit()
    conn.close()

    return redirect(url_for("view_users"))


# ---------------- RUN APP ----------------

if __name__ == "__main__":
    app.run(debug=True)