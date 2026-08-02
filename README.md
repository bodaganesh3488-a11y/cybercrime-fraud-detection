# cybercrime-fraud-detection
Cybercrime and Online Fraud Detection using Machine Learning
# 🛡️ Cybercrime Fraud Detection System

A Flask-based web application that detects fraudulent credit card transactions and spam messages using Machine Learning. The system provides secure user authentication, an admin dashboard, file upload functionality, and real-time prediction results.

---

## 📌 Features

- 🔐 User Registration & Login
- 👨‍💼 Admin Dashboard
- 💳 Credit Card Fraud Detection
- 📩 Spam Message Detection
- 📂 CSV File Upload Support
- 📊 Machine Learning Predictions
- 🗄️ SQLite Database Integration
- 🎨 Responsive User Interface

---

## 🛠️ Technologies Used

### Backend
- Python
- Flask
- SQLite

### Machine Learning
- Scikit-learn
- Pickle
- TF-IDF Vectorizer

### Frontend
- HTML5
- CSS3
- JavaScript

---

## 📁 Project Structure

```
cybercrime-fraud-detection/
│
├── app.py
├── database.py
├── project.py
├── add_admin.py
├── train_message_model.py
│
├── templates/
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   ├── admin_dashboard.html
│   ├── user_dashboard.html
│   ├── upload.html
│   ├── predict.html
│   ├── message.html
│   └── result.html
│
├── uploads/
│
├── model.pkl
├── spam_model.pkl
├── vectorizer.pkl
├── cybercrime.db
├── users.db
└── README.md
```

---

## 🚀 Installation

Clone the repository

```bash
git clone https://github.com/bodaganesh3488-a11y/cybercrime-fraud-detection.git
```

Go to the project folder

```bash
cd cybercrime-fraud-detection
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the application

```bash
python app.py
```

Open your browser

```
http://127.0.0.1:5000
```

---

## 🤖 Machine Learning Models

This project uses two Machine Learning models:

### Credit Card Fraud Detection
- Model stored as `model.pkl`
- Predicts whether a transaction is fraudulent.

### Spam Message Detection
- Model stored as `spam_model.pkl`
- Uses a TF-IDF Vectorizer (`vectorizer.pkl`)
- Predicts whether a message is Spam or Ham.

---

## 📷 Screenshots

Add screenshots of:

- Home Page
- Login Page
- User Dashboard
- Admin Dashboard
- Fraud Prediction
- Spam Detection
- Prediction Result

---

## 📚 Future Improvements

- Prediction History
- Email Alerts
- OTP Authentication
- Deep Learning Models
- REST API
- Cloud Deployment
- User Activity Logs

---

## 👨‍💻 Author

**Boda Ganesh**

GitHub:
https://github.com/bodaganesh3488-a11y

---

## 📄 License

This project is developed for educational and academic purposes.
