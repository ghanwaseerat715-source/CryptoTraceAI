from fastapi import APIRouter
from pydantic import BaseModel
router=APIRouter(prefix="/anomaly",tags=["AI Threat & Anomaly Detection"])
class Finding(BaseModel):
    entropy: float=0
    size_change_ratio: float=0
    suspicious_extension: bool=False
    extension_mismatch: bool=False
    unexpected_modification: bool=False
@router.post("/score")
def score(x:Finding):
    score=0; reasons=[]
    if x.entropy>=7.5: score+=25; reasons.append("High entropy indicator")
    if abs(x.size_change_ratio)>=0.5: score+=20; reasons.append("Large file-size change")
    if x.suspicious_extension: score+=20; reasons.append("Extension is on the configured suspicious list")
    if x.extension_mismatch: score+=20; reasons.append("Extension and detected file type mismatch")
    if x.unexpected_modification: score+=25; reasons.append("Unexpected modification reported")
    score=min(score,100)
    severity="Critical" if score>=80 else "High" if score>=60 else "Medium" if score>=30 else "Low"
    return {"score":score,"severity":severity,"reasons":reasons,"method":"transparent rule-based heuristic","is_ai_model":False}
