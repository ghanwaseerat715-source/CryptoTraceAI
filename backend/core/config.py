import os
from pathlib import Path
DATA_DIR = Path(os.getenv("CRYPTOTRACE_DATA_DIR", "./data")).resolve()
EVIDENCE_DIR = DATA_DIR / "evidence"
REPORT_DIR = DATA_DIR / "reports"
MAX_UPLOAD_MB = int(os.getenv("CRYPTOTRACE_MAX_UPLOAD_MB", "25"))
for directory in (DATA_DIR, EVIDENCE_DIR, REPORT_DIR):
    directory.mkdir(parents=True, exist_ok=True)
