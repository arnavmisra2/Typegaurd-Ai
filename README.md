# 🔐 TypeGuard AI

An AI-powered Behavioral Biometric Authentication System that verifies user identity using keystroke dynamics and Deep Learning (LSTM & GRU). Instead of relying only on passwords, TypeGuard AI analyzes the way a user types to provide an additional layer of security.

---

## 🚀 Features

- 🔑 Behavioral biometric authentication
- 🧠 Deep Learning models (LSTM & GRU)
- 📊 Interactive Streamlit dashboard
- 📈 Authentication confidence visualization
- 🏆 Top-5 prediction display
- 📜 Authentication history
- 📉 Model analytics
- 🎨 Modern cybersecurity-themed UI
- ⚡ Fast authentication with cached models

---

## 🛠️ Tech Stack

### Frontend
- Streamlit
- HTML
- CSS

### Backend
- Python
- TensorFlow
- Scikit-learn
- Pandas
- NumPy

### Machine Learning
- LSTM
- GRU
- StandardScaler
- LabelEncoder

### Dataset
- DSL-StrongPassword Dataset

---

## 📂 Project Structure

```text
TypeGuard AI/
│
├── app.py
├── requirements.txt
├── README.md
│
├── assets/
│   ├── bg.png
│   └── style.css
│
├── components/
│   ├── authentication_card.py
│   ├── charts.py
│   ├── dashboard.py
│   ├── footer.py
│   ├── metrics.py
│   └── navbar.py
│
├── pages/
│   ├── login.py
│   ├── dashboard.py
│   ├── Model_Analytics.py
│   ├── Prediction_history.py
│   └── about.py
│
├── src/
│   ├── authentication.py
│   ├── predict.py
│   ├── preprocessing.py
│   ├── train.py
│   ├── train_test_split.py
│   ├── sequence_generator.py
│   └── config.py
│
├── models/
│   ├── lstm_model.keras
│   ├── gru_model.keras
│   ├── scaler.pkl
│   └── label_encoder.pkl
│
└── data/
    └── DSL-StrongPassword.csv
```

---

## ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/your-username/typeguard-ai.git
```

```bash
cd typeguard-ai
```

### Create Virtual Environment

Windows

```bash
python -m venv venv
venv\Scripts\activate
```

Linux / Mac

```bash
python3 -m venv venv
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Application

```bash
streamlit run app.py
```

---

## 🧠 Authentication Workflow

```
User Login
      │
      ▼
Enter Username
      │
      ▼
Feature Extraction
      │
      ▼
StandardScaler
      │
      ▼
LSTM / GRU Model
      │
      ▼
Identity Prediction
      │
      ▼
Confidence Score
      │
      ▼
Authentication Decision
      │
      ▼
Dashboard
```

---

## 📊 Dashboard

The dashboard provides:

- Authentication Status
- Confidence Score
- Predicted User
- Model Information
- Top-5 Predictions
- Authentication History
- Analytics

---

## 🤖 Models

### LSTM

Long Short-Term Memory networks capture temporal typing patterns and provide high authentication accuracy.

### GRU

Gated Recurrent Units offer faster inference while maintaining competitive performance.

---

## 📈 Dataset

**DSL-StrongPassword Dataset**

Features include:

- Hold Time (H)
- Down-Down Time (DD)
- Up-Down Time (UD)

The dataset contains typing patterns collected from multiple users typing the same password.

---

## 📦 Requirements

```
streamlit
tensorflow
numpy
pandas
scikit-learn
joblib
matplotlib
plotly
pillow
openpyxl
```

---

## 📸 Screenshots

- Login Page
- Authentication Dashboard
- Analytics
- Prediction History
- About Page

(Add screenshots here)

---

## 🔒 Future Improvements

- Real-time keystroke capture
- Multi-factor authentication
- Face recognition integration
- Voice biometrics
- Cloud deployment
- Continuous authentication
- REST API support

---

## 👨‍💻 Author

**Arnav Misra**

- GitHub: https://github.com/arnavmisra2
- LinkedIn: https://linkedin.com/in/arnav-misra

---

## ⭐ If you like this project

Give this repository a ⭐ on GitHub.

---

## 📄 License

This project is licensed under the MIT License.