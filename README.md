# Heart Disease Model Deployment (Streamlit App)

This repository contains an interactive Streamlit web application that deploys the trained Heart Disease classification model to make real-time predictions based on patient clinical parameters.

## Project Architecture
- **Web Framework:** Streamlit
- **ML Pipeline:** Pre-trained Random Forest Classifier / Logistic Regression (Pipeline with Preprocessing)
- **Deployment Interface:** Form inputs for patient metrics with dynamic risk assessment output.

## Folder Structure

```text
Heart-Disease-Model-Deployment/
│
├── app.py
├── data/
│   └── heart_disease_dataset.csv
├── models/
│   └── best_model.pkl
├── notebooks/
├── src/
│   ├── predict.py
│   └── utils.py
├── README.md
├── requirements.txt
└── .gitignore