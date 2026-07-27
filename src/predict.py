import joblib
import pandas as pd


def predict_heart_disease(input_data):
    model = joblib.load("models/best_model.pkl")

    df = pd.DataFrame([input_data])

    prediction = model.predict(df)

    return prediction[0]