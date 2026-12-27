from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from backend.services import cryptanalysis as c
router=APIRouter(prefix="/cryptanalysis",tags=["CipherMind Cryptanalysis"])
class TextRequest(BaseModel):
    text: str
class CipherRequest(BaseModel):
    text: str
    shift: int=3
class VigenereRequest(BaseModel):
    text: str
    key: str
    decrypt: bool=False
@router.post("/analyze")
def analyze(req: TextRequest): return c.analyze(req.text)
@router.post("/caesar")
def caesar(req: CipherRequest): return {"result":c.caesar(req.text,req.shift)}
@router.post("/atbash")
def atbash(req: TextRequest): return {"result":c.atbash(req.text)}
@router.post("/vigenere")
def vigenere(req: VigenereRequest):
    try: return {"result":c.vigenere(req.text,req.key,req.decrypt)}
    except ValueError as e: raise HTTPException(400,str(e))
