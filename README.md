# Student Productivity Predictor (AI/ML Project)

## 📌 Problem Statement
Many students struggle to manage their time effectively due to distractions such as excessive phone usage, poor sleep habits, and lack of focus. This leads to reduced productivity and inefficient study patterns.

## 💡 Solution
This project uses Machine Learning to predict a student's productivity score based on daily habits such as study hours, sleep hours, phone usage, and distraction level.

## ⚙️ Features
- Predicts productivity score (0–100)
- Provides feedback (Low / Average / High productivity)
- Simple command-line interface
- Uses Linear Regression model

## 🧠 Technologies Used
- Python
- Pandas
- Scikit-learn

## 📊 Input Parameters
- Study Hours (per day)
- Sleep Hours (per day)
- Phone Usage (per day)
- Distraction Level (1–10)

## ▶️ How to Run

```bash
pip install -r requirements.txt
python src/train.py
python main.py


Examples:

Enter study hours: 6  
Enter sleep hours: 7  
Enter phone usage hours: 3  
Enter distraction level: 4  

Predicted Productivity Score: 75  
Average productivity, improve consistency.

