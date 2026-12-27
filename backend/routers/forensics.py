import uuid, shutil, hashlib
from pathlib import Path
from fastapi import APIRouter, UploadFile, File, HTTPException
from backend.core.config import EVIDENCE_DIR, MAX_UPLOAD_MB
from backend.services.forensics import analyze_file, hashes
router = APIRouter(prefix="/forensics", tags=["Digital Forensics"])
@router.post("/evidence")
async def upload_evidence(file: UploadFile = File(...)):
    data = await file.read(MAX_UPLOAD_MB * 1024 * 1024 + 1)
    if len(data) > MAX_UPLOAD_MB * 1024 * 1024: raise HTTPException(413, "File exceeds configured upload limit")
    if not data: raise HTTPException(400, "Empty evidence file")
    evidence_id = str(uuid.uuid4())
    safe_name = Path(file.filename or "evidence.bin").name.replace("\\", "_")
    target = EVIDENCE_DIR / f"{evidence_id}_{safe_name}"
    target.write_bytes(data)
    target.chmod(0o444)
    return {"evidence_id": evidence_id, "stored_name": target.name, "original_filename": safe_name, "size": len(data), "intake_hashes": hashes(data), "status": "preserved_copy_created"}
@router.get("/analyze/{stored_name}")
def analyze_evidence(stored_name: str):
    name = Path(stored_name).name
    path = EVIDENCE_DIR / name
    if not path.is_file(): raise HTTPException(404, "Evidence not found")
    result = analyze_file(path)
    result["stored_name"] = name
    return result
