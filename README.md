# 🏠 Building Energy Efficiency Prediction

## Project Overview
This project uses Machine Learning to predict the heating and cooling loads of a building based on its design characteristics.

## Problem Statement
Building design affects energy consumption. This project predicts energy requirements to help understand and improve building energy efficiency.

## Dataset
- **Source:** [UCI Energy Efficiency Dataset](https://archive.ics.uci.edu/dataset/242/energy+efficiency)
- **Samples:** 768
- **Input features:** 8
- **Target variables:** Heating Load and Cooling Load

## Machine Learning Models
- Linear Regression
- Decision Tree Regressor
- Random Forest Regressor

Random Forest performed best among the models tested.

## Technologies Used
- Python
- Pandas
- NumPy
- Scikit-learn
- Joblib
- Streamlit

## Project Structure
```text
building-energy-efficiency-prediction/
├── app.py
├── requirements.txt
├── model_files/
│   ├── energy_efficiency_model.pkl
│   └── feature_names.pkl
└── README.md
```

## How to Run
1. Clone this repository.
2. Install the required libraries:
   `pip install -r requirements.txt`
3. Run the application:
   `streamlit run app.py`

## Application
The Streamlit application accepts building design characteristics and predicts heating and cooling loads.

## Conclusion
This project demonstrates how machine learning can support energy-efficient building design through predictive analysis.
