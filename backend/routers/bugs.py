from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session
from backend.core.db import get_db
from backend.models import Bug
router=APIRouter(prefix="/bugs",tags=["Bug Management"])
class BugIn(BaseModel):
    title:str=Field(min_length=3,max_length=200)
    severity:str="Medium"
    description:str=""
    reproduction_steps:str=""
    status:str="Open"
@router.post("")
def create_bug(x:BugIn,db:Session=Depends(get_db)):
    if x.severity not in ["Critical","High","Medium","Low","Informational"]: raise HTTPException(400,"Invalid severity")
    bug=Bug(**x.model_dump()); db.add(bug); db.commit(); db.refresh(bug)
    return {"id":bug.id,**x.model_dump()}
@router.get("")
def list_bugs(db:Session=Depends(get_db)):
    return [{"id":b.id,"title":b.title,"severity":b.severity,"status":b.status,"description":b.description,"reproduction_steps":b.reproduction_steps} for b in db.query(Bug).order_by(Bug.id.desc()).all()]
@router.patch("/{bug_id}/status")
def update_status(bug_id:int,status:str,db:Session=Depends(get_db)):
    b=db.get(Bug,bug_id)
    if not b: raise HTTPException(404,"Bug not found")
    if status not in ["Open","In Progress","Resolved","Closed"]: raise HTTPException(400,"Invalid status")
    b.status=status; db.commit()
    return {"id":b.id,"status":b.status}
