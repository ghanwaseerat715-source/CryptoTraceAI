import json, hashlib, csv
from io import StringIO, BytesIO
from fastapi import APIRouter
from fastapi.responses import Response
from pydantic import BaseModel
from datetime import datetime, timezone
router=APIRouter(prefix="/reports",tags=["Forensic Reports"])
class ReportIn(BaseModel):
    case_id:str
    investigation_id:str
    evidence_id:str
    findings:dict
    investigator_notes:str=""
@router.post("/generate")
def generate(x:ReportIn,format:str="json"):
    report={"case_id":x.case_id,"investigation_id":x.investigation_id,"evidence_id":x.evidence_id,
            "findings":x.findings,"investigator_notes":x.investigator_notes,
            "generated_at":datetime.now(timezone.utc).isoformat(),
            "interpretation_note":"Separate verified observations from hypotheses in findings."}
    canonical=json.dumps(report,sort_keys=True,separators=(",",":")).encode()
    report["report_sha256"]=hashlib.sha256(canonical).hexdigest()
    if format=="json": return report
    if format=="html":
        body="<h1>CryptoTrace AI Forensic Report</h1><pre>"+json.dumps(report,indent=2)+"</pre>"
        return Response(body,media_type="text/html")
    if format=="csv":
        s=StringIO(); w=csv.writer(s); w.writerow(["field","value"])
        for k,v in report.items(): w.writerow([k,json.dumps(v) if isinstance(v,(dict,list)) else v])
        return Response(s.getvalue(),media_type="text/csv",headers={"Content-Disposition":"attachment; filename=forensic-report.csv"})
    if format=="pdf":
        from reportlab.pdfgen import canvas
        out=BytesIO(); c=canvas.Canvas(out)
        y=800; c.setFont("Helvetica-Bold",16); c.drawString(50,y,"CryptoTrace AI Forensic Report"); y-=35
        c.setFont("Helvetica",9)
        for k,v in report.items():
            line=f"{k}: {str(v)[:130]}"
            c.drawString(50,y,line); y-=15
            if y<60: c.showPage(); y=800
        c.save()
        return Response(out.getvalue(),media_type="application/pdf",headers={"Content-Disposition":"attachment; filename=forensic-report.pdf"})
    return {"error":"format must be json, html, csv or pdf"}
