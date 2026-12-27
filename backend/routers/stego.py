from fastapi import APIRouter, UploadFile, File, HTTPException
from PIL import Image
from io import BytesIO
import math
router=APIRouter(prefix="/steganography",tags=["Hidden Data & Steganography"])
@router.post("/inspect-image")
async def inspect_image(file:UploadFile=File(...)):
    data=await file.read(15*1024*1024+1)
    if len(data)>15*1024*1024: raise HTTPException(413,"Image too large")
    try:
        im=Image.open(BytesIO(data)).convert("RGB")
    except Exception: raise HTTPException(400,"Unsupported or invalid image")
    pixels=list(im.getdata()); total=len(pixels)*3
    ones=sum(channel&1 for pixel in pixels for channel in pixel)
    ratio=ones/total if total else 0
    return {"format":Image.open(BytesIO(data)).format,"width":im.width,"height":im.height,
            "lsb_one_ratio":round(ratio,5),"assessment":"statistical_indicator_only",
            "note":"LSB balance cannot prove or rule out steganography; use corroborating evidence."}
@router.post("/lab/encode")
async def encode(file:UploadFile=File(...), message:str=""):
    try: im=Image.open(BytesIO(await file.read())).convert("RGB")
    except Exception: raise HTTPException(400,"Invalid image")
    payload=message.encode("utf-8")+b"\\x00"
    bits=''.join(f'{b:08b}' for b in payload)
    pixels=list(im.getdata()); capacity=len(pixels)*3
    if len(bits)>capacity: raise HTTPException(400,"Message exceeds image capacity")
    flat=[c for p in pixels for c in p]
    for i,bit in enumerate(bits): flat[i]=(flat[i]&254)|int(bit)
    new=Image.new("RGB",im.size); new.putdata([tuple(flat[i:i+3]) for i in range(0,len(flat),3)])
    out=BytesIO(); new.save(out,format="PNG")
    from fastapi.responses import Response
    return Response(out.getvalue(),media_type="image/png",headers={"Content-Disposition":"attachment; filename=stego.png"})
@router.post("/lab/decode")
async def decode(file:UploadFile=File(...)):
    try: im=Image.open(BytesIO(await file.read())).convert("RGB")
    except Exception: raise HTTPException(400,"Invalid image")
    bits=''.join(str(c&1) for p in im.getdata() for c in p)
    raw=bytearray()
    for i in range(0,len(bits)-7,8):
        b=int(bits[i:i+8],2)
        if b==0: break
        raw.append(b)
    try: message=raw.decode("utf-8")
    except UnicodeDecodeError: raise HTTPException(422,"No valid UTF-8 LSB message found")
    return {"message":message}
