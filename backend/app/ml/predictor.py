
import joblib
import pandas as pd
import numpy as np
import os

MODELS_DIR = os.path.join(os.path.dirname(__file__), "models")

class DiseasePredictor:
    def __init__(self, model_name: str):
        self.model_path = os.path.join(MODELS_DIR, f"{model_name}.pkl")
        self.model = None

    def load_model(self):
        if not self.model:
            if not os.path.exists(self.model_path):
                raise FileNotFoundError(f"Model {self.model_path} not found")
            self.model = joblib.load(self.model_path)
    
    def predict(self, input_data: dict) -> tuple[int, float]:
        self.load_model()
        df = pd.DataFrame([input_data])
        prediction = self.model.predict(df)[0]
        prob = self.model.predict_proba(df)[0].max() if hasattr(self.model, "predict_proba") else 0.85
        return int(prediction), float(prob)

heart_predictor = DiseasePredictor("heart_disease")
ckd_predictor = DiseasePredictor("ckd")
liver_predictor = DiseasePredictor("liver_disease")
anemia_predictor = DiseasePredictor("anemia")
