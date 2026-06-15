from fastapi import FastAPI
import joblib
import pandas as pd

app = FastAPI()
model = joblib.load("model.pkl")
features = joblib.load("features.pkl")

@app.post("/predict")
def predict(data: dict):
    try:
        # Create empty dataframe with training features
        df = pd.DataFrame(columns=features)
        df.loc[0] = 0  # initialize all features with 0
        # Fill only provided inputs
        for key, value in data.items():
            if key in df.columns:
                df.at[0, key] = value
        prediction = model.predict(df)[0]
        return {
            "churn_prediction": int(prediction)
        }
    except Exception as e:
        return {
            "error": "Prediction failed",
            "details": str(e)
        }
