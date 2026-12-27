from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.core.db import Base, engine
from backend import models
from backend.routers import forensics, crypto, encryption, integrity, stego, anomaly, bugs, tests, reports, cases
Base.metadata.create_all(bind=engine)
app = FastAPI(title="CryptoTrace AI", version="1.0.0", description="Digital forensics and classical cryptanalysis platform")
app.add_middleware(CORSMiddleware, allow_origins=["http://localhost:5173"], allow_credentials=True, allow_methods=["*"], allow_headers=["*"])
for router in [forensics.router, crypto.router, encryption.router, integrity.router, stego.router, anomaly.router, bugs.router, tests.router, reports.router, cases.router]:
    app.include_router(router, prefix="/api")
@app.get("/")
def root(): return {"name":"CryptoTrace AI","status":"operational","docs":"/docs"}
@app.get("/health")
def health(): return {"status":"ok"}
