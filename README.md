# 🏠 BUILDING ENERGY EFFICIENCY PREDICTION

### *Smarter Building Design Through Machine Learning*

An end-to-end Machine Learning project that predicts **Heating Load and Cooling Load** based on building design characteristics.

[![LIVE DEMO](https://img.shields.io/badge/🚀_LIVE_DEMO-OPEN_APPLICATION-2EA44F?style=for-the-badge)](https://building-energy-efficiency-prediction-nrbixwgpwubnkqeb9uvsbb.streamlit.app/)

---

## 🌟 PROJECT OVERVIEW

How do architectural features influence a building's energy requirements?

This project explores that question using **Machine Learning**. By analysing different building design characteristics, the trained model predicts the heating and cooling loads of a building.

**Project Goal:** To understand the relationship between building design and energy demand through data-driven predictions.

---

## 📊 DATASET

**UCI Energy Efficiency Dataset**

| Dataset Details | Information |
|:---|:---|
| Total Building Configurations | **768** |
| Input Features | **8** |
| Prediction Targets | **2** |
| Learning Approach | Supervised Learning |
| Problem Type | Regression |

**Input Features**

- Relative Compactness
- Surface Area
- Wall Area
- Roof Area
- Overall Height
- Orientation
- Glazing Area
- Glazing Area Distribution

**Target Variables**

- 🔥 Heating Load
- ❄️ Cooling Load

🔗 [Explore the Original Dataset](https://archive.ics.uci.edu/dataset/242/energy+efficiency)

---

## ⚙️ MACHINE LEARNING WORKFLOW

The project follows an end-to-end machine learning pipeline:

```text
       DATASET COLLECTION
               ↓
      DATA PREPROCESSING
               ↓
 EXPLORATORY DATA ANALYSIS
               ↓
        MODEL TRAINING
               ↓
       MODEL EVALUATION
               ↓
      MODEL COMPARISON
               ↓
    RANDOM FOREST SELECTION
               ↓
    STREAMLIT DEPLOYMENT
               ↓
   HEATING & COOLING PREDICTIONS
```

---

## 🤖 MACHINE LEARNING MODELS

Three regression algorithms were trained and compared:

| Algorithm | Description |
|:---|:---|
| **Linear Regression** | Baseline prediction model |
| **Decision Tree Regressor** | Tree-based regression model |
| **Random Forest Regressor** | Selected final model |

### Model Evaluation

The models were evaluated using:

- **MAE** – Mean Absolute Error
- **RMSE** – Root Mean Squared Error
- **R² Score** – Coefficient of Determination

🏆 **Random Forest** achieved the strongest overall performance among the tested models.

---

## ✨ KEY PROJECT HIGHLIGHTS

- Data cleaning and preprocessing.
- Exploratory Data Analysis (EDA).
- Visualisation of building characteristics.
- Training and comparison of three regression models.
- Model evaluation using multiple performance metrics.
- Feature importance analysis.
- Actual vs. Predicted visualisations.
- Interactive predictions through a deployed web application.

---

## 🛠️ TECHNOLOGIES & TOOLS

| Technology | Purpose |
|:---|:---|
| **Python** | Programming language |
| **Pandas** | Data manipulation |
| **NumPy** | Numerical operations |
| **Scikit-learn** | Machine Learning |
| **Joblib** | Saving and loading trained models |
| **Streamlit** | Web application development |
| **Google Colab** | Model development and experimentation |

---

## 🚀 LIVE APPLICATION

The trained model is integrated into an interactive **Streamlit application**.

Users can enter building design characteristics and obtain predictions for:

🔥 **Heating Load**

❄️ **Cooling Load**

### Try the Application

[![Open Streamlit App](https://img.shields.io/badge/🚀_OPEN_LIVE_APPLICATION-Visit_App-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://building-energy-efficiency-prediction-nrbixwgpwubnkqeb9uvsbb.streamlit.app/)

---

## 💻 RUN THE PROJECT LOCALLY

Follow these steps to run the application on your computer.

**1. Clone the repository**

```bash
git clone https://github.com/Geethika040708/building-energy-efficiency-prediction.git
```

**2. Navigate to the project folder**

```bash
cd building-energy-efficiency-prediction
```

**3. Install the required libraries**

```bash
pip install -r requirements.txt
```

**4. Launch the application**

```bash
streamlit run app.py
```

---

## 📁 PROJECT STRUCTURE

```text
building-energy-efficiency-prediction/
│
├── app.py
│
├── requirements.txt
│
├── model_files/
│   ├── energy_efficiency_model.pkl
│   └── feature_names.pkl
│
└── README.md
```

---

## 🎯 PROJECT OUTCOME

Successfully developed and deployed an end-to-end Machine Learning application that predicts building heating and cooling loads from architectural design characteristics.

The project demonstrates how **data analysis, machine learning and web deployment** can come together to solve a practical prediction problem.

## 🖥️ Application Preview

### Home Page
![Application Home Page](screenshots/home.png)

### Prediction Results
![Prediction Results](screenshots/prediction.png)
---

## 👩‍💻 ABOUT THE DEVELOPER

**Geethika**

*Individual Machine Learning Project*

**Winter Series 2026 | ACE – AI & ML**

*Learning through data. Building with intelligence.*

⭐ **Thank you for exploring my project!**
