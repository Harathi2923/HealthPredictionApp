🏥 Health Prediction Application

Overview

The Health Prediction Application is a Python-based web application developed using Streamlit and SQLite. The application allows users to manage patient health records and predict possible health risks based on blood test parameters.

This project was developed as part of the Junior AI/ML Developer technical assessment.

---

Features

Patient Management (CRUD Operations)

- Add new patient records
- View all patient records
- Update patient information
- Delete patient records

Health Prediction

The application predicts possible health conditions based on:

- Glucose
- Haemoglobin
- Cholesterol

Possible prediction results:

- Healthy
- Diabetes Risk
- Heart Disease Risk
- Low Haemoglobin Risk

Data Validation

- Full Name validation
- Email validation
- Date of Birth restricted from 1950 to current date

Database

- SQLite database used for persistent storage
- Automatic table creation

---

Technologies Used

- Python
- Streamlit
- SQLite
- Pandas

---

Project Structure

HealthPredictionApp

├── app.py
├── database.py
├── model.py
├── patients.db
├── requirements.txt
├── README.md
└── screenshots

---

Installation

Clone Repository

git clone <repository-link>

Navigate to Project

cd HealthPredictionApp

Install Dependencies

pip install -r requirements.txt

Run Application

streamlit run app.py

---

Sample Prediction Logic

Condition| Result
Glucose > 140| Diabetes Risk
Cholesterol > 200| Heart Disease Risk
Haemoglobin < 12| Low Haemoglobin Risk
Otherwise| Healthy

---

Screenshots

Add screenshots of:

- Main Dashboard
- Add Patient Form
- Health Prediction Result
- Patient Records Table
- Update Patient Record
- Delete Patient Record

---

Future Improvements

- Machine Learning Model Integration
- Health Risk Scoring System
- Search and Filter Functionality
- Export Records to Excel/PDF
- User Authentication

---

Author

Harathi Gaddam

Junior AI/ML Developer Assessment Project