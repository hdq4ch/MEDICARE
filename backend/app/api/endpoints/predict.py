
from fastapi import APIRouter, Depends
from app.schemas.prediction import HeartDiseaseInput, CKDInput, PredictionResult
from app.ml.predictor import heart_predictor, ckd_predictor
from app.api.endpoints.auth import get_current_user
from app.models.user import User

router = APIRouter()

@router.post("/heart", response_model=PredictionResult)
def predict_heart_disease(data: HeartDiseaseInput, current_user: User = Depends(get_current_user)):
    prediction, prob = heart_predictor.predict(data.dict())
    return PredictionResult(
        disease="Heart Disease",
        has_disease=prediction == 1,
        probability=prob,
        status="High Risk" if prediction == 1 else "Low Risk"
    )

@router.post("/ckd", response_model=PredictionResult)
def predict_ckd(data: CKDInput, current_user: User = Depends(get_current_user)):
    prediction, prob = ckd_predictor.predict(data.dict())
    return PredictionResult(
        disease="Chronic Kidney Disease",
        has_disease=prediction == 1,
        probability=prob,
        status="High Risk" if prediction == 1 else "Low Risk"
    )
from app.schemas.prediction import LiverInput, AnemiaInput
from app.ml.predictor import liver_predictor, anemia_predictor

@router.post("/liver", response_model=PredictionResult)
def predict_liver(data: LiverInput, current_user: User = Depends(get_current_user)):
    prediction, prob = liver_predictor.predict(data.dict())
    return PredictionResult(
        disease="Liver Disease",
        has_disease=prediction == 1,
        probability=prob,
        status="High Risk" if prediction == 1 else "Low Risk"
    )

@router.post("/anemia", response_model=PredictionResult)
def predict_anemia(data: AnemiaInput, current_user: User = Depends(get_current_user)):
    prediction, prob = anemia_predictor.predict(data.dict())
    return PredictionResult(
        disease="Anemia",
        has_disease=prediction == 1,
        probability=prob,
        status="High Risk" if prediction == 1 else "Low Risk"
    )
