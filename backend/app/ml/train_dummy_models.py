
import joblib
import os
import pandas as pd
from sklearn.linear_model import LogisticRegression
from xgboost import XGBClassifier

MODELS_DIR = os.path.join(os.path.dirname(__file__), "models")
os.makedirs(MODELS_DIR, exist_ok=True)

# Train Heart
X_train_heart = pd.DataFrame({
    'age': [50, 60], 'sex': [1, 0], 'cp': [0, 1], 'trestbps': [120, 140],
    'chol': [200, 250], 'fbs': [0, 1], 'restecg': [0, 1], 'thalach': [150, 120],
    'exang': [0, 1], 'oldpeak': [1.0, 2.0], 'slope': [1, 2], 'ca': [0, 1], 'thal': [1, 2]
})
y_train_heart = [0, 1]
clf_heart = LogisticRegression().fit(X_train_heart, y_train_heart)
joblib.dump(clf_heart, os.path.join(MODELS_DIR, "heart_disease.pkl"))

# Train CKD
X_train_ckd = pd.DataFrame([{f'f{i}': i for i in range(24)}, {f'f{i}': 1 for i in range(24)}])
X_train_ckd.columns = [
    'age', 'bp', 'sg', 'al', 'su', 'rbc', 'pc', 'pcc', 'ba', 'bgr', 'bu', 'sc', 'sod', 'pot',
    'hemo', 'pcv', 'wc', 'rc', 'htn', 'dm', 'cad', 'appet', 'pe', 'ane'
]
y_train_ckd = [0, 1]
clf_ckd = XGBClassifier().fit(X_train_ckd, y_train_ckd)
joblib.dump(clf_ckd, os.path.join(MODELS_DIR, "ckd.pkl"))
# Append Liver and Anemia
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from xgboost import XGBClassifier
import joblib
import os

MODELS_DIR = os.path.join(os.path.dirname(__file__), "models")

# Liver
X_train_liver = pd.DataFrame({
    'Age': [30, 40], 'Gender': [1, 0], 'Total_Bilirubin': [0.5, 1.2], 'Direct_Bilirubin': [0.2, 0.5],
    'Alkaline_Phosphotase': [150, 200], 'Alamine_Aminotransferase': [30, 60],
    'Aspartate_Aminotransferase': [30, 70], 'Total_Protiens': [6.5, 7.5], 
    'Albumin': [3.5, 4.0], 'Albumin_and_Globulin_Ratio': [1.0, 1.2]
})
y_train_liver = [0, 1]
clf_liver = RandomForestClassifier().fit(X_train_liver, y_train_liver)
joblib.dump(clf_liver, os.path.join(MODELS_DIR, "liver_disease.pkl"))

# Anemia
X_train_anemia = pd.DataFrame({
    'Hemoglobin': [10.5, 13.5], 'RBC_Count': [3.5, 4.5], 'Plasma_Iron': [50, 80],
    'Ferritin': [15, 45], 'Transferrin': [200, 250]
})
y_train_anemia = [1, 0]
clf_anemia = XGBClassifier().fit(X_train_anemia, y_train_anemia)
joblib.dump(clf_anemia, os.path.join(MODELS_DIR, "anemia.pkl"))
