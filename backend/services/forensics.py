import hashlib, json, zipfile
from pathlib import Path
from datetime import datetime, timezone
from PIL import Image
from io import BytesIO

SIGNATURES = [
    (b"%PDF-", "PDF"), (b"PK\\x03\\x04", "ZIP/DOCX"), (b"\\x89PNG\\r\\n\\x1a\\n", "PNG"),
    (b"\\xff\\xd8\\xff", "JPEG"), (b"BM", "BMP"), (b"RIFF", "RIFF container"),
    (b"ID3", "MP3"), (b"fLaC", "FLAC")
]
def hashes(data: bytes):
    return {name: hashlib.new(name, data).hexdigest() for name in ("md5","sha1","sha256","sha512")}
def identify(data: bytes):
    for sig, kind in SIGNATURES:
        if data.startswith(sig): return kind
    return "Unknown / signature not recognized"
def analyze_file(path: Path):
    data = path.read_bytes()
    result = {"filename": path.name, "size": len(data), "file_type": identify(data), "hashes": hashes(data),
              "analyzed_at": datetime.now(timezone.utc).isoformat(), "metadata": {}, "observations": []}
    if data.startswith(b"PK\\x03\\x04"):
        try:
            with zipfile.ZipFile(BytesIO(data)) as z:
                result["metadata"]["archive_entries"] = len(z.infolist())
                result["metadata"]["encrypted_entries"] = [i.filename for i in z.infolist() if i.flag_bits & 1]
        except zipfile.BadZipFile: result["observations"].append("ZIP signature present but archive structure is invalid.")
    if result["file_type"] == "PNG":
        try:
            im = Image.open(BytesIO(data))
            result["metadata"].update({"width": im.width, "height": im.height, "mode": im.mode, "format": im.format})
        except Exception: result["observations"].append("PNG signature present but image parser could not decode it.")
    if b"PK\\x05\\x06" in data and result["file_type"] != "ZIP/DOCX":
        result["observations"].append("ZIP end-of-central-directory marker found away from expected signature context.")
    return result
