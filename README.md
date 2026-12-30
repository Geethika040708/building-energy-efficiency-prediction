# 🏠 Building Energy Efficiency Prediction

### Turning Building Design Data into Energy Predictions

An end-to-end Machine Learning project that predicts **Heating Load and Cooling Load** using building design characteristics.

\<p align="center">   \<a href="[https://building-energy-efficiency-prediction-nrbixwgpwubnkqeb9uvsbb.streamlit.app/](https://building-energy-efficiency-prediction-nrbixwgpwubnkqeb9uvsbb.streamlit.app/)">     \<img src="[https://img.shields.io/badge/🚀\_Explore_Live_App-Click_Here-FF4B4B?style=for-the-badge](https://img.shields.io/badge/🚀_Explore_Live_App-Click_Here-FF4B4B?style=for-the-badge)" alt="Live Application"/>   \</a> \</p>

---

## 💡 About the Project

How do building design features influence energy requirements?

This project explores that question using Machine Learning. By analysing architectural characteristics, the model predicts the heating and cooling loads of a building.

## 📊 Dataset

**UCI Energy Efficiency Dataset**

| Dataset Details         | Information |
| ----------------------- | ----------: |
| Building configurations |         768 |
| Input features          |           8 |
| Prediction targets      |           2 |
| Task                    |  Regression |

🔗 [View Dataset](https://archive.ics.uci.edu/dataset/242/energy+efficiency)

## ⚙️ Machine Learning Workflow

```text
Dataset
   ↓
Data Preprocessing
   ↓
Exploratory Data Analysis
   ↓
Model Training
   ↓
Model Evaluation
   ↓
Best Model Selection
   ↓
Streamlit Deployment
   ↓
Energy Load Prediction
```

## 🤖 Models Implemented

| Model                   | Purpose               |
| ----------------------- | --------------------- |
| Linear Regression       | Baseline prediction   |
| Decision Tree Regressor | Tree-based prediction |
| Random Forest Regressor | Final selected model  |

Models were compared using **MAE, RMSE and R² Score**. Random Forest achieved the best overall results among the models tested.

## ✨ Key Features

- Predicts both heating and cooling loads.
- Analyses building design characteristics.
- Compares three machine learning algorithms.
- Includes model evaluation and feature importance analysis.
- Provides an interactive web application for predictions.

## 🛠️ Tech Stack




\


## 🌐 Live Application

Enter building design details and get predictions for:

- 🔥 Heating Load
- ❄️ Cooling Load

[**🚀 Launch the Building Energy Prediction App**](https://building-energy-efficiency-prediction-nrbixwgpwubnkqeb9uvsbb.streamlit.app/)

## 💻 Run Locally

```bash
git clone https://github.com/Geethika040708/building-energy-efficiency-prediction.git

cd building-energy-efficiency-prediction

pip install -r requirements.txt

streamlit run app.py
```

## 📁 Project Structure

```text
building-energy-efficiency-prediction/
│
├── app.py
├── requirements.txt
├── model_files/
│   ├── energy_efficiency_model.pkl
│   └── feature_names.pkl
└── README.md
```

## 🎯 Outcome

Successfully developed and deployed a machine learning application that predicts building heating and cooling loads from design characteristics.

---

\<p align="center">
&#x20; \<b>👩‍💻 Developed by Geethika\</b>\<br/>
&#x20; Winter Series 2026 | ACE – AI & ML\<br/>\<br/>
&#x20; ⭐ Thanks for exploring my project!
\</p>
