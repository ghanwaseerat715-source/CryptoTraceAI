import math, zipfile
from io import BytesIO
from fastapi import APIRouter, UploadFile, File, HTTPException
router=APIRouter(prefix="/encryption",tags=["Encrypted File Analyzer"])
def entropy(data):
    if not data:return 0.0
    return round(-sum((data.count(bytes([b]))/len(data))*math.log2(data.count(bytes([b]))/len(data)) for b in set(data)),4)
@router.post("/inspect")
async def inspect(file: UploadFile=File(...)):
    data=await file.read(25*1024*1024+1)
    if len(data)>25*1024*1024: raise HTTPException(413,"File too large")
    result={"filename":file.filename,"size":len(data),"entropy_bits_per_byte":entropy(data),"encryption_status":"unknown","indicators":[]}
    if data.startswith(b"PK\\x03\\x04"):
        try:
            with zipfile.ZipFile(BytesIO(data)) as z:
                encrypted=[i.filename for i in z.infolist() if i.flag_bits&1]
                result["encrypted_zip_entries"]=encrypted
                if encrypted: result["encryption_status"]="encrypted_entries_indicated"; result["indicators"].append("ZIP general-purpose bit flag indicates encryption.")
                else: result["encryption_status"]="no_encrypted_entries_indicated"
        except zipfile.BadZipFile: result["indicators"].append("ZIP-like signature but archive parsing failed.")
    elif data.startswith(b"%PDF-"):
        result["indicators"].append("PDF detected. Password protection requires parsing the PDF encryption dictionary.")
        try:
            from pypdf import PdfReader
            reader=PdfReader(BytesIO(data), strict=False)
            result["encryption_status"]="encrypted" if reader.is_encrypted else "not_encrypted"
        except Exception: result["encryption_status"]="undetermined"
    if result["entropy_bits_per_byte"]>7.5:
        result["indicators"].append("High byte entropy observed; this alone does not prove encryption or identify an algorithm.")
    return result
