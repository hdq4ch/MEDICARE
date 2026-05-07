# ML Datasets for MEDINTEL

Place your downloaded CSV files here before running `train_models.py`.

## 📥 Where to Get Each Dataset

### 1. Heart Disease (Auto-downloaded)
- **Source:** UCI Machine Learning Repository — Cleveland Heart Disease Dataset
- **URL:** https://archive.ics.uci.edu/dataset/45/heart+disease
- **File name:** `heart.csv` *(only needed if auto-download fails)*
- **Rows:** 303 | **Features:** 13

---

### 2. Chronic Kidney Disease (Auto-downloaded)
- **Source:** Kaggle — CKD Disease Dataset
- **URL:** https://www.kaggle.com/datasets/mansoordaku/ckdisease
- **File name:** `kidney_disease.csv` *(only needed if auto-download fails)*
- **Rows:** 400 | **Features:** 24

---

### 3. Liver Disease (Auto-downloaded)
- **Source:** UCI — Indian Liver Patient Dataset (ILPD)
- **URL:** https://archive.ics.uci.edu/dataset/225/ilpd+indian+liver+patient+dataset
- **File name:** `indian_liver.csv` *(only needed if auto-download fails)*
- **Rows:** 583 | **Features:** 10

---

### 4. Anemia Detection (Manual download required)
- **Source:** Kaggle — Anemia Types Classification
- **URL:** https://www.kaggle.com/datasets/ehababoelnaga/anemia-types-classification
- **File name:** `anemia.csv` ← **Save it here!**
- **Rows:** ~1400 | **Features:** 6 (Gender, Hemoglobin, MCH, MCHC, MCV, Result)

> **Note:** If the anemia CSV is not found, the script will auto-generate
> a clinically realistic synthetic dataset as a fallback.

---

## 🚀 How to Train

```bash
cd backend
python -m app.ml.train_models
```

Models will be saved to `backend/app/ml/models/`
