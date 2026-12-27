import hashlib, json, uuid
from pathlib import Path
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from backend.core.config import DATA_DIR
router=APIRouter(prefix="/integrity",tags=["File Integrity Monitoring"])
BASELINES=DATA_DIR/"baselines.json"
class BaselineRequest(BaseModel):
    files: list[str]
def digest(path):
    h=hashlib.sha256()
    with open(path,"rb") as f:
        for chunk in iter(lambda:f.read(1024*1024),b""):h.update(chunk)
    return h.hexdigest()
@router.post("/baseline")
def create_baseline(req:BaselineRequest):
    records={}
    for raw in req.files:
        p=Path(raw).resolve()
        if not p.is_file(): raise HTTPException(400,f"Not a file: {raw}")
        records[str(p)]={"sha256":digest(p),"size":p.stat().st_size,"mtime_ns":p.stat().st_mtime_ns}
    payload={"baseline_id":str(uuid.uuid4()),"files":records}
    BASELINES.write_text(json.dumps(payload,indent=2))
    return payload
@router.get("/compare")
def compare():
    if not BASELINES.exists(): raise HTTPException(404,"No baseline exists")
    baseline=json.loads(BASELINES.read_text()); events=[]
    for name,old in baseline["files"].items():
        p=Path(name)
        if not p.exists(): events.append({"path":name,"event":"deleted"})
        else:
            current=digest(p)
            if current!=old["sha256"]: events.append({"path":name,"event":"modified","old_sha256":old["sha256"],"current_sha256":current})
    return {"baseline_id":baseline["baseline_id"],"events":events,"unchanged":len(baseline["files"])-len(events)}
