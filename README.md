🏠 Building Energy Efficiency Prediction

Smarter Building Design Through Machine Learning

An end-to-end Machine Learning project that predicts Heating Load and Cooling Load using building design characteristics.

""Live Demo" (https://img.shields.io/badge/🚀_LIVE_DEMO-Try_the_Application-FF4B4B?style=for-the-badge)" (https://building-energy-efficiency-prediction-nrbixwgpwubnkqeb9uvsbb.streamlit.app/)

---

🌟 Project Overview

Building design influences energy requirements. This project uses Machine Learning to analyse architectural characteristics and predict the heating and cooling loads of a building.

Objective: Understand how building design affects energy demand through data-driven predictions.

📊 Dataset

UCI Energy Efficiency Dataset

Dataset Information| Details
Building configurations| 768
Input features| 8
Target variables| 2
Problem type| Regression

Input Features: Relative Compactness, Surface Area, Wall Area, Roof Area, Overall Height, Orientation, Glazing Area and Glazing Area Distribution.

Prediction Targets: Heating Load and Cooling Load.

"Explore the Original Dataset" (https://archive.ics.uci.edu/dataset/242/energy+efficiency)

⚙️ Project Workflow

Dataset Collection
       ↓
Data Preprocessing
       ↓
Exploratory Data Analysis
       ↓
Model Training
       ↓
Model Evaluation
       ↓
Model Comparison
       ↓
Random Forest Selection
       ↓
Streamlit Deployment
       ↓
Heating & Cooling Predictions

🤖 Machine Learning Models

Algorithm| Purpose
Linear Regression| Baseline model
Decision Tree Regressor| Tree-based model
Random Forest Regressor| Final selected model

Evaluation Metrics: MAE, RMSE and R² Score.

Random Forest achieved the strongest overall performance among the tested models.

✨ Key Highlights

- Data cleaning and exploratory analysis.
- Visualisation and feature correlation analysis.
- Training and comparison of three regression models.
- Feature importance analysis.
- Actual vs. predicted visualisation.
- Interactive web-based predictions.

🛠️ Technologies Used

"Python" (https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
"Pandas" (https://img.shields.io/badge/Pandas-150458?style=flat-square&logo=pandas&logoColor=white)
"NumPy" (https://img.shields.io/badge/NumPy-013243?style=flat-square&logo=numpy&logoColor=white)
"Scikit-learn" (https://img.shields.io/badge/Scikit--learn-F7931E?style=flat-square&logo=scikitlearn&logoColor=white)
"Streamlit" (https://img.shields.io/badge/Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)

🚀 Live Application

Enter building design characteristics and get predictions for:

- 🔥 Heating Load
- ❄️ Cooling Load

"Launch the Live Application →" (https://building-energy-efficiency-prediction-nrbixwgpwubnkqeb9uvsbb.streamlit.app/)

💻 Run Locally

git clone https://github.com/Geethika040708/building-energy-efficiency-prediction.git

cd building-energy-efficiency-prediction

pip install -r requirements.txt

streamlit run app.py

📂 Project Structure

building-energy-efficiency-prediction/
│
├── app.py
├── requirements.txt
├── model_files/
│   ├── energy_efficiency_model.pkl
│   └── feature_names.pkl
│
└── README.md

🎯 Project Outcome

Developed and deployed an interactive Machine Learning application that predicts building heating and cooling loads using architectural design characteristics.

---

👩‍💻 Developed by Geethika

Winter Series 2026 | ACE – AI & ML

Learning through data. Building with intelligence.
