"""
MEDINTEL — Real ML Model Training Script
=========================================
Trains 4 disease prediction models on real public datasets.

Datasets used:
1. Heart Disease   → UCI Heart Disease Dataset (Cleveland)
2. CKD             → UCI Chronic Kidney Disease Dataset
3. Liver Disease   → Indian Liver Patient Dataset (ILPD)
4. Anemia          → Anemia Detection Dataset (Kaggle / synthetic-real blend)

Run this script ONCE to generate the .pkl files:
    cd backend
    python -m app.ml.train_models

Requirements: pip install scikit-learn xgboost pandas numpy joblib requests
"""

import os
import io
import joblib
import requests
import numpy as np
import pandas as pd

from sklearn.model_selection import train_test_split, cross_val_score, StratifiedKFold
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score, classification_report, roc_auc_score, confusion_matrix
)
from xgboost import XGBClassifier

# ─────────────────────────────────────────────────────────────────────────────
# Where models are saved
# ─────────────────────────────────────────────────────────────────────────────
MODELS_DIR = os.path.join(os.path.dirname(__file__), "models")
os.makedirs(MODELS_DIR, exist_ok=True)


def save_model(model, name: str):
    path = os.path.join(MODELS_DIR, f"{name}.pkl")
    joblib.dump(model, path)
    print(f"  ✅ Saved → {path}")


def evaluate(model, X_test, y_test, name: str):
    y_pred = model.predict(X_test)
    y_prob = model.predict_proba(X_test)[:, 1] if hasattr(model, "predict_proba") else None
    acc = accuracy_score(y_test, y_pred)
    roc = roc_auc_score(y_test, y_prob) if y_prob is not None else "N/A"
    print(f"\n  📊 {name} Results:")
    print(f"     Accuracy : {acc:.4f}")
    print(f"     ROC-AUC  : {roc:.4f}" if isinstance(roc, float) else f"     ROC-AUC  : {roc}")
    print(f"     Confusion Matrix:\n{confusion_matrix(y_test, y_pred)}")
    print(classification_report(y_test, y_pred))


# ═════════════════════════════════════════════════════════════════════════════
#  1. HEART DISEASE  (UCI Cleveland Dataset)
#     Features: age, sex, cp, trestbps, chol, fbs, restecg,
#               thalach, exang, oldpeak, slope, ca, thal
#     Target: 0 = No Disease, 1 = Disease
# ═════════════════════════════════════════════════════════════════════════════
def train_heart():
    print("\n" + "="*60)
    print("❤️  Training: Heart Disease Model")
    print("="*60)

    # Download from UCI repository
    url = "https://archive.ics.uci.edu/ml/machine-learning-databases/heart-disease/processed.cleveland.data"
    cols = ['age','sex','cp','trestbps','chol','fbs','restecg',
            'thalach','exang','oldpeak','slope','ca','thal','target']
    try:
        df = pd.read_csv(url, header=None, names=cols, na_values='?')
        print(f"  📥 Loaded Heart Disease dataset: {df.shape}")
    except Exception as e:
        print(f"  ⚠️  Could not download dataset: {e}")
        print("  ℹ️  Using local file. Please download from:")
        print("      https://archive.ics.uci.edu/dataset/45/heart+disease")
        print("      Save as: backend/app/ml/data/heart.csv")
        df = pd.read_csv(os.path.join(os.path.dirname(__file__), "data", "heart.csv"),
                         header=None, names=cols, na_values='?')

    # Binarize target: 0 = no disease, 1 = disease present
    df['target'] = (df['target'] > 0).astype(int)

    X = df.drop('target', axis=1)
    y = df['target']

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    # Pipeline: impute missing → scale → Gradient Boosting
    model = Pipeline([
        ('imputer', SimpleImputer(strategy='median')),
        ('scaler', StandardScaler()),
        ('clf', GradientBoostingClassifier(
            n_estimators=200, learning_rate=0.05,
            max_depth=4, random_state=42
        ))
    ])

    # Cross-validation
    cv_scores = cross_val_score(model, X, y, cv=StratifiedKFold(5), scoring='roc_auc')
    print(f"  🔁 CV ROC-AUC: {cv_scores.mean():.4f} ± {cv_scores.std():.4f}")

    model.fit(X_train, y_train)
    evaluate(model, X_test, y_test, "Heart Disease")
    save_model(model, "heart_disease")


# ═════════════════════════════════════════════════════════════════════════════
#  2. CHRONIC KIDNEY DISEASE (UCI CKD Dataset)
#     Features: age, bp, sg, al, su, rbc, pc, pcc, ba, bgr, bu, sc,
#               sod, pot, hemo, pcv, wc, rc, htn, dm, cad, appet, pe, ane
#     Target: ckd (1) or notckd (0)
# ═════════════════════════════════════════════════════════════════════════════
def train_ckd():
    print("\n" + "="*60)
    print("🫘  Training: Chronic Kidney Disease Model")
    print("="*60)

    url = "https://archive.ics.uci.edu/ml/machine-learning-databases/00336/Chronic_Kidney_Disease.rar"
    # The CKD dataset is in .arff format from UCI - we'll load the CSV version from another source
    # Alternative: Use the processed CSV from the original dataset
    csv_url = "https://raw.githubusercontent.com/dsrscientist/dataset1/master/kidney_disease.csv"

    try:
        df = pd.read_csv(csv_url)
        print(f"  📥 Loaded CKD dataset: {df.shape}")
    except Exception as e:
        print(f"  ⚠️  Could not download: {e}")
        print("  ℹ️  Using local file. Download from Kaggle:")
        print("      https://www.kaggle.com/datasets/mansoordaku/ckdisease")
        print("      Save as: backend/app/ml/data/kidney_disease.csv")
        df = pd.read_csv(os.path.join(os.path.dirname(__file__), "data", "kidney_disease.csv"))

    # ── Preprocessing ──
    # Drop 'id' column if present
    if 'id' in df.columns:
        df = df.drop('id', axis=1)

    # Standard column names
    df.columns = ['age','bp','sg','al','su','rbc','pc','pcc','ba','bgr','bu','sc',
                  'sod','pot','hemo','pcv','wc','rc','htn','dm','cad','appet','pe','ane','classification']

    # Encode target
    df['classification'] = df['classification'].str.strip()
    df['classification'] = df['classification'].map({'ckd': 1, 'notckd': 0, 'ckd\t': 1})

    # Clean and encode all columns
    # Categorical columns in CKD
    cat_cols = ['rbc','pc','pcc','ba','htn','dm','cad','appet','pe','ane']
    bin_map = {'normal': 0, 'abnormal': 1, 'present': 1, 'notpresent': 0,
               'yes': 1, 'no': 0, 'good': 1, 'poor': 0, '\tno': 0, '\tyes': 1,
               '\tnormal': 0, ' yes': 1}

    for col in cat_cols:
        df[col] = df[col].astype(str).str.strip().str.lower().map(bin_map)

    # Numeric columns — coerce errors to NaN
    num_cols = ['age','bp','sg','al','su','bgr','bu','sc','sod','pot','hemo','pcv','wc','rc']
    for col in num_cols:
        df[col] = pd.to_numeric(df[col], errors='coerce')

    df = df.dropna(subset=['classification'])
    X = df.drop('classification', axis=1)
    y = df['classification'].astype(int)

    print(f"  📊 Dataset shape after cleaning: {X.shape}")
    print(f"  🏷️  Class distribution: {y.value_counts().to_dict()}")

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    model = Pipeline([
        ('imputer', SimpleImputer(strategy='median')),
        ('scaler', StandardScaler()),
        ('clf', XGBClassifier(
            n_estimators=200, max_depth=5, learning_rate=0.05,
            use_label_encoder=False, eval_metric='logloss',
            random_state=42, n_jobs=-1
        ))
    ])

    cv_scores = cross_val_score(model, X, y, cv=StratifiedKFold(5), scoring='roc_auc')
    print(f"  🔁 CV ROC-AUC: {cv_scores.mean():.4f} ± {cv_scores.std():.4f}")

    model.fit(X_train, y_train)
    evaluate(model, X_test, y_test, "CKD")
    save_model(model, "ckd")


# ═════════════════════════════════════════════════════════════════════════════
#  3. LIVER DISEASE (Indian Liver Patient Dataset - ILPD)
#     Features: Age, Gender, Total_Bilirubin, Direct_Bilirubin,
#               Alkaline_Phosphotase, Alamine_Aminotransferase,
#               Aspartate_Aminotransferase, Total_Protiens,
#               Albumin, Albumin_and_Globulin_Ratio
#     Target: 1 = Liver Patient, 2 = Not Liver Patient → mapped to 1/0
# ═════════════════════════════════════════════════════════════════════════════
def train_liver():
    print("\n" + "="*60)
    print("🫀  Training: Liver Disease Model")
    print("="*60)

    url = "https://archive.ics.uci.edu/ml/machine-learning-databases/00225/Indian%20Liver%20Patient%20Dataset%20(ILPD).csv"
    cols = ['Age','Gender','Total_Bilirubin','Direct_Bilirubin',
            'Alkaline_Phosphotase','Alamine_Aminotransferase',
            'Aspartate_Aminotransferase','Total_Protiens',
            'Albumin','Albumin_and_Globulin_Ratio','Dataset']

    try:
        df = pd.read_csv(url, header=None, names=cols)
        print(f"  📥 Loaded Liver Disease dataset: {df.shape}")
    except Exception as e:
        print(f"  ⚠️  Could not download: {e}")
        print("  ℹ️  Using local file. Download from UCI:")
        print("      https://archive.ics.uci.edu/dataset/225/ilpd+indian+liver+patient+dataset")
        print("      Save as: backend/app/ml/data/indian_liver.csv")
        df = pd.read_csv(os.path.join(os.path.dirname(__file__), "data", "indian_liver.csv"),
                         header=None, names=cols)

    # Target: 1 = liver patient, 2 = no liver disease → remap
    df['Dataset'] = df['Dataset'].map({1: 1, 2: 0})

    # Encode gender
    df['Gender'] = LabelEncoder().fit_transform(df['Gender'].astype(str))

    # Handle missing values in Albumin_and_Globulin_Ratio
    df['Albumin_and_Globulin_Ratio'] = df['Albumin_and_Globulin_Ratio'].fillna(
        df['Albumin_and_Globulin_Ratio'].median()
    )

    X = df.drop('Dataset', axis=1)
    y = df['Dataset']

    print(f"  📊 Dataset shape: {X.shape}")
    print(f"  🏷️  Class distribution: {y.value_counts().to_dict()}")

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    model = Pipeline([
        ('imputer', SimpleImputer(strategy='median')),
        ('scaler', StandardScaler()),
        ('clf', RandomForestClassifier(
            n_estimators=300, max_depth=10, min_samples_split=4,
            class_weight='balanced', random_state=42, n_jobs=-1
        ))
    ])

    cv_scores = cross_val_score(model, X, y, cv=StratifiedKFold(5), scoring='roc_auc')
    print(f"  🔁 CV ROC-AUC: {cv_scores.mean():.4f} ± {cv_scores.std():.4f}")

    model.fit(X_train, y_train)
    evaluate(model, X_test, y_test, "Liver Disease")
    save_model(model, "liver_disease")


# ═════════════════════════════════════════════════════════════════════════════
#  4. ANEMIA (Blood CBC Anemia Detection Dataset)
#     Features: Hemoglobin, RBC_Count, Plasma_Iron, Ferritin, Transferrin
#     Target: 0 = No Anemia, 1 = Anemia
#
#     Dataset: https://www.kaggle.com/datasets/ehababoelnaga/anemia-types-classification
#     Download and save as: backend/app/ml/data/anemia.csv
#
#     If not available, we build a realistic synthetic dataset from known
#     clinical reference ranges (as a fallback only).
# ═════════════════════════════════════════════════════════════════════════════
def train_anemia():
    print("\n" + "="*60)
    print("🩸  Training: Anemia Model")
    print("="*60)

    # Try to load from local file first
    local_path = os.path.join(os.path.dirname(__file__), "data", "anemia.csv")
    kaggle_url = "https://raw.githubusercontent.com/ayberkuckun/Anemia-Detection/main/anemia.csv"

    try:
        df = pd.read_csv(kaggle_url)
        print(f"  📥 Loaded Anemia dataset from GitHub mirror: {df.shape}")
        print(f"  📋 Columns: {list(df.columns)}")
    except Exception:
        if os.path.exists(local_path):
            df = pd.read_csv(local_path)
            print(f"  📥 Loaded Anemia dataset from local file: {df.shape}")
        else:
            print("  ⚠️  No anemia dataset found. Generating clinically-realistic synthetic data.")
            print("  ℹ️  For real training, download from Kaggle:")
            print("      https://www.kaggle.com/datasets/ehababoelnaga/anemia-types-classification")
            print("      Save as: backend/app/ml/data/anemia.csv")
            df = _generate_anemia_data()

    # Normalize column names
    df.columns = [c.strip() for c in df.columns]

    # Handle various column name formats
    rename_map = {
        'Gender': 'Gender', 'Hemoglobin': 'Hemoglobin',
        'MCH': 'MCH', 'MCHC': 'MCHC', 'MCV': 'MCV', 'Result': 'Result'
    }

    # If it's the Kaggle format with Hemoglobin, MCH, MCHC, MCV, Result
    if 'Result' in df.columns:
        # Encode Gender if present
        if 'Gender' in df.columns:
            df['Gender'] = LabelEncoder().fit_transform(df['Gender'].astype(str))
        feature_cols = [c for c in df.columns if c != 'Result']
        X = df[feature_cols]
        y = df['Result'].astype(int)
    elif set(['Hemoglobin', 'RBC_Count', 'Plasma_Iron', 'Ferritin', 'Transferrin']).issubset(df.columns):
        X = df[['Hemoglobin', 'RBC_Count', 'Plasma_Iron', 'Ferritin', 'Transferrin']]
        y = df['Anemia'].astype(int) if 'Anemia' in df.columns else df.iloc[:, -1].astype(int)
    else:
        # Fallback: use last column as target
        X = df.iloc[:, :-1]
        y = df.iloc[:, -1].astype(int)

    print(f"  📊 Features: {list(X.columns)}")
    print(f"  📊 Dataset shape: {X.shape}")
    print(f"  🏷️  Class distribution: {y.value_counts().to_dict()}")

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    model = Pipeline([
        ('imputer', SimpleImputer(strategy='median')),
        ('scaler', StandardScaler()),
        ('clf', XGBClassifier(
            n_estimators=150, max_depth=4, learning_rate=0.1,
            use_label_encoder=False, eval_metric='logloss',
            random_state=42, n_jobs=-1
        ))
    ])

    cv_scores = cross_val_score(model, X, y, cv=StratifiedKFold(5), scoring='roc_auc')
    print(f"  🔁 CV ROC-AUC: {cv_scores.mean():.4f} ± {cv_scores.std():.4f}")

    model.fit(X_train, y_train)
    evaluate(model, X_test, y_test, "Anemia")
    save_model(model, "anemia")


def _generate_anemia_data(n=1000, seed=42):
    """
    Generate clinically realistic synthetic anemia data based on
    WHO/clinical reference ranges. This is only a fallback.
    """
    np.random.seed(seed)
    n_each = n // 2

    # ── Anemia cases ──
    anemia = pd.DataFrame({
        'Hemoglobin': np.random.normal(9.5, 1.5, n_each).clip(5, 12),     # Low Hgb
        'RBC_Count':  np.random.normal(3.2, 0.4, n_each).clip(2.0, 4.0),  # Low RBC
        'Plasma_Iron': np.random.normal(45, 15, n_each).clip(10, 80),      # Low iron
        'Ferritin':    np.random.normal(8,  5,  n_each).clip(1, 20),       # Low ferritin
        'Transferrin': np.random.normal(310, 40, n_each).clip(200, 450),   # High transferrin
        'Anemia': 1
    })

    # ── Normal cases ──
    normal = pd.DataFrame({
        'Hemoglobin': np.random.normal(14.0, 1.2, n_each).clip(12, 18),
        'RBC_Count':  np.random.normal(4.5, 0.4, n_each).clip(3.8, 6.0),
        'Plasma_Iron': np.random.normal(90, 20, n_each).clip(60, 160),
        'Ferritin':    np.random.normal(60, 25, n_each).clip(20, 200),
        'Transferrin': np.random.normal(240, 30, n_each).clip(180, 320),
        'Anemia': 0
    })

    df = pd.concat([anemia, normal]).sample(frac=1, random_state=seed).reset_index(drop=True)
    # Add some noise / realistic overlap
    df['Hemoglobin'] += np.random.normal(0, 0.5, len(df))
    return df


# ─────────────────────────────────────────────────────────────────────────────
#  MAIN
# ─────────────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    print("\n🚀 MEDINTEL Model Training Pipeline")
    print("=" * 60)

    # Create data directory for storing downloaded CSVs
    data_dir = os.path.join(os.path.dirname(__file__), "data")
    os.makedirs(data_dir, exist_ok=True)
    print(f"📁 Models will be saved to: {MODELS_DIR}")
    print(f"📁 Put your CSV datasets in: {data_dir}")

    train_heart()
    train_ckd()
    train_liver()
    train_anemia()

    print("\n" + "="*60)
    print("✅ All models trained and saved!")
    print(f"📁 Location: {MODELS_DIR}")
    print("="*60)
