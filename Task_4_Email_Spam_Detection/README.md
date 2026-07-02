# 🛡️ SpamLens AI

> An intelligent Email Spam Detection web application powered by Machine Learning Natural Language Processing and Flask.

![Python](https://img.shields.io/badge/Python-3.12-blue?style=for-the-badge&logo=python)
![Flask](https://img.shields.io/badge/Flask-Web%20Framework-black?style=for-the-badge&logo=flask)
![Scikit Learn](https://img.shields.io/badge/Scikit--Learn-ML-orange?style=for-the-badge&logo=scikitlearn)
![NLP](https://img.shields.io/badge/NLP-TFIDF-green?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-success?style=for-the-badge)

---

## 📌 Overview

SpamLens AI is a Machine Learning powered web application that classifies email messages as **Spam** or **Not Spam** in real time.

The project uses **Natural Language Processing (NLP)** techniques to clean textual data before converting it into numerical features using **TF-IDF Vectorization**. These features are then passed to a trained **Support Vector Machine (Linear SVM)** model for prediction.

The application is built with **Flask** and provides a clean modern user interface for testing email messages instantly.

---

## 🔗 Live Demo

https://spamlens-ai.onrender.com

---

# ✨ Features

- Intelligent Email Spam Detection
- Modern Responsive UI
- Natural Language Processing Pipeline
- Support Vector Machine Classifier
- TF-IDF Feature Extraction
- Real-time Prediction
- Flask Backend
- Clean and Minimal Design
- Fast Response Time

---

# 🚀 Demo

### Home Page

Paste any email message into the input box.

↓

Text Preprocessing

↓

TF-IDF Vectorization

↓

Linear Support Vector Machine

↓

Spam / Not Spam Prediction

---

# 🧠 Machine Learning Workflow

```
Raw Email
      │
      ▼
Lowercase Conversion
      │
      ▼
Tokenization
      │
      ▼
Remove Special Characters
      │
      ▼
Remove Stopwords
      │
      ▼
Porter Stemming
      │
      ▼
TF-IDF Vectorization
      │
      ▼
Linear Support Vector Machine
      │
      ▼
Prediction
```

---

# 🛠️ Tech Stack

### Frontend

- HTML5
- CSS3
- JavaScript

### Backend

- Flask

### Machine Learning

- Scikit-learn
- Linear Support Vector Machine (LinearSVC)

### Natural Language Processing

- NLTK
- Porter Stemmer
- Tokenization
- Stopword Removal

### Data Processing

- Pandas
- NumPy

### Model Serialization

- Pickle

---

# 📂 Project Structure

```
SpamLens-AI/
│
├── static/
│   ├── css/
│   │     └── style.css
│   │
│   ├── js/
│   │     └── script.js
│   │
│   └── images/
│         └── favicon.png
│
├── templates/
│   ├── index.html
│   └── result.html
│
├── Dataset.csv
├── spam_model.pkl
├── vectorizer.pkl
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

# ⚙️ Dataset

The model was trained on the **SMS Spam Collection Dataset** containing thousands of labeled SMS messages.

Classes:

- Ham
- Spam

---

# 🧹 NLP Preprocessing

Before prediction every email passes through the following preprocessing pipeline.

- Convert text to lowercase
- Tokenization
- Remove punctuation
- Remove stopwords
- Remove special characters
- Porter Stemming
- TF-IDF Vectorization

---

# 🤖 Machine Learning Model

Several models were tested during development.

| Model | Accuracy |
|--------|---------:|
| Multinomial Naive Bayes | 97.75% |
| Logistic Regression | 94.53% |
| Linear Support Vector Machine | ⭐ 98.02% |

**Final Selected Model**

✅ Linear Support Vector Machine (LinearSVC)

Reason:

- Highest Accuracy
- Better Generalization
- High Precision
- Excellent Spam Detection Performance

---

# 📊 Performance

| Metric | Score |
|---------|-------|
| Accuracy | 98.02% |
| Precision | 97.06% |
| Recall | 88.00% |
| F1 Score | 92.31% |

---

# 📦 Installation

Clone the repository

```bash
git clone https://github.com/BhvyaVaish/SpamLens-AI.git
```

Move into the project

```bash
cd SpamLens-AI
```

Create Virtual Environment

```bash
python -m venv .venv
```

Activate Environment

### Windows

```bash
.venv\Scripts\activate
```

### Linux / macOS

```bash
source .venv/bin/activate
```

Install Dependencies

```bash
pip install -r requirements.txt
```

Run the application

```bash
python app.py
```

Open

```
http://127.0.0.1:5000
```

---

# 💻 Example

### Input

```
Congratulations!

You have won ₹50,000.

Click the link below to claim your reward.
```

Prediction

```
Spam
```

---

### Input

```
Hi Bhvya,

The project meeting has been shifted to 3 PM tomorrow.

Thanks.
```

Prediction

```
Not Spam
```

---

# 📚 Libraries Used

- Flask
- Scikit-learn
- Pandas
- NumPy
- NLTK
- Pickle

---

# 👨‍💻 Author

### Bhvya Vaish

LinkedIn

https://linkedin.com/in/bhvya-vaish

---

# ⭐ If you found this project useful

Give this repository a ⭐ on GitHub.
