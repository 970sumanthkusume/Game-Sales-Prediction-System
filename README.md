# 🎮 Game Sales Prediction System

An end-to-end **Machine Learning web application** that predicts the total earnings of video games based on development features and market positioning.

---

## 🚀 Project Overview

This project demonstrates the complete lifecycle of a **Data Science product**, starting from data preprocessing and model training to deploying a functional web interface.

By leveraging a **Decision Tree Regressor**, the system identifies relationships between game attributes such as critic scores, platform exclusivity, and other development factors to estimate financial success.

---

## 📊 Technical Architecture

The application follows a **three-tier architecture**:

### 1️⃣ Data Layer

* Cleaned CSV datasets containing historical video game sales records.
* Data preprocessing performed using Pandas and NumPy.

### 2️⃣ Logic Layer

* Machine Learning pipeline built using Scikit-Learn.
* Tuned Decision Tree Regression model for prediction.

### 3️⃣ Presentation Layer

* Flask-based web application.
* Responsive user interface styled using HTML5 and CSS Grid.

---

## 🤖 Machine Learning Model

**Algorithm:** Decision Tree Regressor

### Hyperparameter Tuning

* `max_depth = 9` → Captures non-linear relationships while preventing overfitting.
* `max_leaf_nodes = 90` → Controls model complexity.
* `min_samples_leaf = 2` → Ensures statistically meaningful leaf nodes.

### Performance Metric

* Model evaluated using **R² (R-squared score)** to measure prediction accuracy and variance coverage.

---

## 🛠️ Tech Stack

**Languages**

* Python
* HTML5
* CSS3

**Framework**

* Flask

**Libraries**

* Scikit-Learn
* Pandas
* NumPy
* Pickle

**Tools**

* Git & GitHub (Version Control)
* VS Code

---

## 🎯 Features

* Predict video game earnings using Machine Learning
* Interactive web interface
* Real-time prediction results
* End-to-end ML pipeline implementation
* Clean and responsive UI

---

## 📁 Project Structure

```
Game-Sales-Prediction/
│
├── app.py
├── model.pkl
├── requirements.txt
├── README.md
├── dataset/
│   └── games_sales.csv
├── templates/
│   └── index.html
├── static/
│   └── style.css
└── notebook/
    └── training.ipynb
```

---

## ⚙️ Installation & Setup

### 1. Clone Repository

```
git clone https://github.com/yourusername/Game-Sales-Prediction.git
```

### 2. Navigate to Project Folder

```
cd Game-Sales-Prediction
```

### 3. Install Dependencies

```
pip install -r requirements.txt
```

### 4. Run Application

```
python app.py
```

### 5. Open in Browser

```
http://127.0.0.1:5000/
```

---

## 📸 Application Preview

(Add screenshots of your web application here)

---

## 📈 Future Improvements

* Deploy application to cloud (Azure / Render)
* Add multiple ML models comparison
* Improve UI with Bootstrap or React
* Add visualization dashboards

---

## 👨‍💻 Author

**Sumanth Kusume**
B.Tech Engineer | Data engineer|Data analyst

---

## ⭐ Acknowledgement

This project was developed as part of hands-on learning in Machine Learning and Full Stack Development to demonstrate real-world predictive analytics implementation.

---
