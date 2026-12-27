from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session
from backend.core.db import get_db
from backend.models import Case
router=APIRouter(prefix="/cases",tags=["Case Management"])
class CaseIn(BaseModel):
    title:str=Field(min_length=3,max_length=200)
    description:str=""
@router.post("")
def create_case(x:CaseIn,db:Session=Depends(get_db)):
    c=Case(**x.model_dump());db.add(c);db.commit();db.refresh(c)
    return {"id":c.id,"title":c.title,"description":c.description,"created_at":c.created_at.isoformat()}
@router.get("")
def list_cases(db:Session=Depends(get_db)):
    return [{"id":c.id,"title":c.title,"description":c.description,"created_at":c.created_at.isoformat()} for c in db.query(Case).order_by(Case.id.desc()).all()]
