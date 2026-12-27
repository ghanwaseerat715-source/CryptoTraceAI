from fastapi import APIRouter
from backend.services.forensics import hashes, identify
from backend.services.cryptanalysis import caesar, vigenere
router=APIRouter(prefix="/tests",tags=["Security Testing"])
@router.post("/self-check")
def self_check():
    checks=[
      {"name":"SHA-256 deterministic hashing","passed":hashes(b"abc")["sha256"]=="ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"},
      {"name":"PNG signature recognition","passed":identify(b"\\x89PNG\\r\\n\\x1a\\nrest")=="PNG"},
      {"name":"Caesar transform","passed":caesar("ABC",3)=="DEF"},
      {"name":"Vigenere transform","passed":vigenere("ATTACKATDAWN","LEMON")=="LXFOPVEFRNHR"}
    ]
    return {"checks":checks,"passed":sum(c["passed"] for c in checks),"failed":sum(not c["passed"] for c in checks)}
